# 与英语知识库的风格对齐记录

语文仓库沿用 `miloding/primary-to-junior-english-kb` 的公开结构：中文根 README、分学段 README、CSV 主数据、字段说明、NOTICE、CITATION.cff、贡献说明、脚本和验证入口。

对应关系：

| 英语仓库 | 语文仓库 |
|---|---|
| `primary/data/vocab/` | `primary/data/characters/` 与 `primary/data/words/` |
| `primary/data/grammar/` | `bridge/` 的字形、字音和册次纵向表 |
| `primary/data/units/` | `primary/data/units/` |
| `bridge/` | `bridge/`，用于识写进阶和字音进阶 |
| `primary/scripts/check_learned.py` | `primary/scripts/check_characters.py` 与 `query.py` |
| `LICENSE` + `LICENSE-DATA` | 同样区分脚本 MIT 与有权授权的数据/文档 CC BY-NC-SA 4.0 |

语文额外保留应用层：背诵清单和“语文园地”专题。公开版只发布结构化索引、维护者自己的概括和研究判断，不发布教材页面内容。
