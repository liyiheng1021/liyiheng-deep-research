"""Read a UTF-8 claim ledger and flag issues for human review. Python 3.9+."""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date

FIELDS = ("claim", "origin", "source", "locator", "asof", "stance")


def day(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("expected YYYY-MM-DD")
    return parsed


def audit(stream, cutoff=None, expected=()):
    groups = {key: [] for key in expected}
    reader = csv.DictReader(stream, strict=True)
    header = reader.fieldnames or []
    if len(header) != len(set(header)) or not set(FIELDS) <= set(header):
        raise ValueError("require unique headers including " + ",".join(FIELDS))
    for row in reader:
        line = reader.line_num
        if None in row or any(not (row[k] or "").strip() for k in FIELDS):
            raise ValueError(f"line {line}: extra columns or missing value")
        claim, origin, source, _, asof, stance = (row[k].strip() for k in FIELDS)
        if stance not in ("support", "challenge", "context"):
            raise ValueError(f"line {line}: invalid stance")
        try:
            available = day(asof)
        except ValueError as exc:
            raise ValueError(f"line {line}: invalid asof date") from exc
        groups.setdefault(claim, []).append(
            (line, origin.casefold(), source.split("#", 1)[0], available, stance)
        )
    if not groups:
        raise ValueError("no claims")
    result = []
    for claim, rows in groups.items():
        by_origin, by_source = defaultdict(list), defaultdict(set)
        late, challenges, support, context = [], [], [], []
        for line, origin, source, available, stance in rows:
            if cutoff and available > cutoff:
                late.append(line)
                continue
            if stance == "challenge":
                challenges.append(line)
            elif stance == "context":
                context.append(line)
            else:
                support.append(line)
                by_origin[origin].append(line)
                by_source[source].add(origin)
        flags = []
        if not support:
            flags.append("no_support")
        elif len(by_origin) == 1:
            flags.append("one_declared_origin")
        if any(len(ids) > 1 for ids in by_source.values()):
            flags.append("same_reference_multiple_origins")
        if challenges:
            flags.append("review_challenge")
        if late:
            flags.append("after_cutoff")
        result.append(dict(claim=claim, declared_support_origins=len(by_origin),
                           support_rows=support, challenge_rows=challenges,
                           context_rows=context, excluded_rows=late,
                           repeated_origin_rows=[v for v in by_origin.values() if len(v) > 1],
                           flags=flags))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger")
    parser.add_argument("--cutoff", type=day, help="Inclusive public availability date")
    parser.add_argument("--expect", action="append", default=[], help="Expected claim ID, repeatable")
    args = parser.parse_args()
    try:
        with open(args.ledger, encoding="utf-8-sig", newline="") as stream:
            result = audit(stream, args.cutoff, args.expect)
    except (ValueError, csv.Error, OSError) as exc:
        parser.error(str(exc))
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
