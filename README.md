# 小学语文识字与写字知识库

**primary-chinese-kb** · 署名：吉娜教育 / Milo Ding

把中国小学语文一至六年级十二册教材中的识字、写字、词语和相关学习线索整理成可检索、可计算的结构化数据，服务于教师备课、教研和后续应用开发。

> 本仓库不含教材 PDF、扫描件、页图、全文 OCR、原课文或原版音频。教材著作权归人民教育出版社及相关权利人所有，详见 [`NOTICE.md`](NOTICE.md)。

> **配套英语资料**：小学到初中的英语词汇、语法、跨学段衔接与练习，见同一维护者的[小学到初中英语知识库](https://github.com/miloding/primary-to-junior-english-kb)。

## 这个仓库回答什么问题

- 每册、每课的识字表和写字表分别有哪些字？
- 识字和写字字项的本课目标音、简释和推荐组词是什么，哪些保留两词例外？
- 附录词语表有哪些词，如何按册和课检索？
- 识字、写字和字音线索怎样跨十二册递进？
- 哪些课文有教材明示的背诵要求？“语文园地”各栏目在解决什么问题？

## 目录

```text
primary/
  data/characters/   识字表、写字表：总表与分册表
  data/words/        附录词语表：总表与分册表
  data/units/        册、单元、课次和版本状态
  data/curriculum/   十二册范围和字段口径
  docs/              字段说明、已知限制
  scripts/           查询与结构检查工具
bridge/              字形、字音和册次纵向索引
applications/
  recitation/        背诵清单及日积月累索引
  gardens/            语文园地栏目清单与研究说明
scripts/              全量验证入口
```

## 当前范围和状态

| 册次 | 状态 | 备注 |
|---|---|---|
| 一上—三下、四上、五上、六上 | 已归档新版资料 | 数据保留本项目的核查边界，不宣称出版社认证 |
| 四下、五下、六下 | 用户授权早期版 | 正式版到后需要逐项比对 |

当前整合基线包含 5661 个目标字项、2197 个附录词语项；其中识字含蓝字 3161、写字 2500，已配两词 5425 项，保留组词例外 236 项。161 个蓝字单列记录。用户协作候选尚未统一审音并入正式主表，28 组/42 课次项按当前维护规则暂挂。

应用数据另含：68 条教材明示背诵要求（67 条课文、1 条其他栏目），84 条日积月累和六下 10 篇古诗词诵读另列；语文园地专题包含 84 个园地、356 条栏目记录（333 条园地栏目，23 条低年级同段编排的口语交际/写话另标）。

## 数据口径

识字表、写字表和词语表始终分开。目标字保留本课目标音、简释和推荐词；推荐词是本项目的教学整理，不是教材原文逐句转载，也不是社会词频排名。已有资料中“首次出现”只表示现有目标表的记录位置，不等于正文首次出现、教材体系首次学习或学生已经掌握。

四下、五下、六下的版本状态必须连同数据使用。组词例外、资料缺页、细字或遮挡限制均保留，不用生造组合填满数量。当前成果未经过独立教师签审，也未进行课堂效果实验。

## 使用示例

CSV 均为 UTF-8（带 BOM），可用 Excel 或 pandas 读取：

```python
import pandas as pd
chars = pd.read_csv("primary/data/characters/recognition_all.csv", encoding="utf-8-sig")
writing = pd.read_csv("primary/data/characters/writing_all.csv", encoding="utf-8-sig")
```

查询某册某单元的字项：

```bash
python3 primary/scripts/query.py --book 5B --unit 2 --kind writing
```

运行结构检查：

```bash
python3 scripts/validate.py
```

## 许可证与版权

- `primary/scripts/`、`scripts/` 中的脚本：MIT License，见 [`LICENSE`](LICENSE)。
- 本项目有权授权的数据整理、字段标注、纵向索引、研究说明和原创工具文档：CC BY-NC-SA 4.0，见 [`LICENSE-DATA`](LICENSE-DATA)。
- 教材课文、插图、页图、音频、版式、扫描件和大段教材表达不在本项目许可证授权范围内。本仓库不提供这些内容，也不构成教材授权转载。

## 贡献与纠错

请在 Issue 中写明文件、行或记录 ID、问题描述和可核对依据。维护者会先核对版本状态和原始证据，再决定是否修改。正式版 PDF 发布后，四下、五下、六下将建立独立差异记录，不直接覆盖早期版历史。

## 相关知识库

- **小学到初中英语知识库**：[https://github.com/miloding/primary-to-junior-english-kb](https://github.com/miloding/primary-to-junior-english-kb)
  - 内容：按册、单元整理的英语词汇与语法，跨学段衔接、配套练习和用词检查工具。
  - 两个仓库由 **吉娜教育 / Milo Ding** 维护，分别提供语文与英语资料；使用时请同时查看各自的版本状态、质量说明和许可证。

## 署名

> 吉娜教育 / Milo Ding：小学语文识字与写字知识库，https://github.com/miloding/primary-chinese-kb

更多字段说明见 [`primary/README.md`](primary/README.md) 和 [`primary/docs/notes.md`](primary/docs/notes.md)。
