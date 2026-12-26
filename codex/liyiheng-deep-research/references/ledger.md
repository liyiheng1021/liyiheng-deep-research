# 证据表与截止日复核

将每个命题写成一句可检验的话，给一个编号。同一命题可以有多条证据。表格用 UTF-8 CSV，字段沿用 research-evidence-check 的六列。下例为虚构数据。

```csv
claim,origin,source,locator,asof,stance
C1,甲公司公告01,公告01.pdf,第3页,2026-03-01,support
C1,甲公司公告01,转载文章.txt,第2段,2026-03-02,support
C1,客户验收记录,验收表.xlsx,明细!B9,2026-03-12,challenge
C1,甲公司更正02,更正02.pdf,第1页,2026-04-02,challenge
```

- claim 为命题编号。origin 为底层证据标识，名称统一，转载和同一底稿复用同一编号。机构相同的不同文件仍需判断是否独立。来源不明的转述仅列 context。
- source 为完整网址或本地文件路径，locator 为具体定位。asof 为该版本最早可获取日，格式 YYYY-MM-DD，另列 period 可记数据所属期。日期不明的材料单列待核，不用报告期末日代填。盘中时点另按时区和具体时间手工过滤。
- stance 为支持 support、反驳或实质削弱 challenge、背景 context。未查到反例不能填 challenge。可增列 value、unit、scope、note 表明单位和口径。
- 在技能根目录运行以下命令，按需替换 CSV 路径、截止日和命题编号。使用 Python 3.9 或更新版本，可按环境将 python 替换为 python3。没有 Python 时可手工按命题分组，先排除超期材料，再统计独立底层来源并逐条处理反证。

```text
python -I -B -X utf8 scripts/audit.py evidence.csv --cutoff 2026-03-31 --expect C1 --expect C2
```

示例中 C1 有一个声明的支持来源，表中第 2、3 行同源，第 4 行需要复核，第 5 行因超期排除。C2 完全没有证据。未提供 --expect 时只能检查已出现的命题。未提供 --cutoff 时不排除晚期资料。

逐项查看 JSON 标出的行号。same_reference_multiple_origins 表示同一地址标注多个来源，回看是否为汇编。脚本不访问网址，不能判断独立性、内容真伪或反证是否已解决。只有一个权威原文也可能足以证明条文明文。退出码 0 表示解析成功，2 表示输入错误。
