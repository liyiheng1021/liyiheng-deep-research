# 李以恒深度研究专家

**李以恒观点 · 企业尽调、行业研究与政策分析**

一个判断如何形成？先明确要验证什么，再比较不同解释。每份研究都应让读者看清关键证据、计算依据、最有力的反证，以及在什么条件下需要改判。

## 下载与使用

| 版本 | 文件 | 用法 |
| --- | --- | --- |
| WorkBuddy | [专家包 ZIP](workbuddy/liyiheng-deep-research.zip) | 包含专家配置、头像、示例提问、研究方法和证据检查脚本。在已有的「我的专家」中可按名称召唤，ZIP 用于备份或上传。 |
| Codex | [技能包 ZIP](codex/liyiheng-deep-research.zip) · [浏览源码](codex/liyiheng-deep-research/SKILL.md) | 解压后将含有 `SKILL.md` 的整个 `liyiheng-deep-research` 文件夹放入 `~/.codex/skills/`，在新会话输入 `$liyiheng-deep-research` 调用。 |
| 分析逻辑海报 | [高清 PNG](posters/analysis-logic.png) · [分享 JPG](posters/analysis-logic-share.jpg) | 高清版 1620 × 5471，分享版 1080 × 3647。 |

## 一次调研怎么做

以“利润翻倍是否说明主营业务变强”为例。

1. **拆解问题。** 固定公司、比较期间、合并范围和披露截止日，分别检验主营改善与一次性收益增加两种解释。
2. **追溯来源。** 对照年报、财报附注和客户披露。多篇报道若来自同一份公告，只按一个底层来源计。
3. **复算与反证。** 从销量、价格和单位成本入手，比较剔除两期一次性损益后的利润变化。若毛利下滑，继续追查利润来源。
4. **形成判断。** 分开列示已证实的事实、估算与推断。若材料冲突，说明差异及采信依据。若证据不足，列出需要补查的材料和改判条件。

### 可直接使用的提问

> 请研究这家公司近三年的利润增长。根据截至指定日期可获得的资料，拆分主营业务和一次性收益的影响，核对现金流。给出原始出处、复算过程、最强反证和还不能确认的事项。

### 证据表复核

[证据表示例与字段说明](codex/liyiheng-deep-research/references/ledger.md) · [专题核验方法](codex/liyiheng-deep-research/references/topics.md)

可选脚本使用 Python 3.9 或更高版本，仅依赖标准库。在 Codex 技能目录下，将示例表保存为 `evidence.csv` 后运行以下命令。

```shell
python -I -B -X utf8 scripts/audit.py evidence.csv --cutoff 2026-03-31 --expect C1 --expect C2
```

脚本按已填信息标记同源记录、反证、超期材料与缺失命题。它不会联网核实原文或自动判断结论真伪。外部数据的可用范围取决于实际授权，仓库未附带账号、客户数据或数据服务订阅。

## 分析逻辑

[![李以恒深度调研，一个判断如何形成](posters/analysis-logic-share.jpg)](posters/analysis-logic.png)
