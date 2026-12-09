# 字段说明

CSV为UTF-8带BOM。册次用`1A`至`6B`，A上册、B下册。`unit`保留教材真实单元，`lesson`保留识字/课文的课号；`lesson_id`是公开版的统一课组标识，`lesson_order`按册内原有顺序排列，不是教材页码。

## 识字与写字

`data/characters/recognition_all.csv`和`writing_all.csv`分别保存识字表与写字表，分册文件为同一总表的严格子集。

| 字段 | 含义 |
|---|---|
| `entry_id` | 独立公开ID，如`1A-R-0001`、`1A-W-0001`；R识字、W写字 |
| `book / unit / lesson_id / lesson_order / lesson / lesson_title` | 册次、真实单元、课组位置、课号和篇名 |
| `entry_order` | 原表中本课的字序 |
| `table / requirement` | `recognition / writing`；`recognize / write / new_pronunciation` |
| `blue_new_pronunciation` | `true`表示蓝色已学字的新读音记录，不自动成为新写字目标 |
| `character / pronunciation / meaning` | 目标字、本课目标音与本课简释；不覆盖汉字所有义项 |
| `word_1 / word_2` | 已审定基线的推荐词，可为空；不自动补齐 |
| `word_n_pinyin` | 推荐词在当前基线中的拼音整理，实际语流变调不由进度工具判断 |
| `word_n_origin` | 课文合适词或常用补充等选词来源分类，不提供原文引句 |
| `word_n_target_pronunciation / word_n_relation` | 目标字在词内的读音标记及与本课音的关系 |
| `word_n_later_characters` | 搭配中在十二册目标表较晚列入或未列入的字；不代表孩子实际不认识 |
| `word_count / word_status` | 已有推荐词数；`two_words`或`exception` |
| `exception_note / usage_note` | 组合限制、异读及用法说明；“未找到”不等于字典中不存在 |
| `edition_status / data_version` | 资料版本状态及冻结基线版本 |

## 附录词语表

`data/words/all_words.csv`独立于目标字表。一条教材词项为一条记录，保留`word`、`pronunciation`、`meaning`、册次单元课号、`entry_order`（课内序）和`book_order`（全册序）。个别词组没有对应目标字课组时`lesson_id`留空，不编造关联。某册未设独立词语表时，分册CSV仅有表头。

## 版本状态

- `archived_revised_edition`：项目已归档新版资料，非出版社认证标记。
- `early_version_pending_formal_comparison`：四下、五下、六下早期版，待可信正式版对照。它们参与统计时仍须保留此标记。

## 协作层

尚未统一审音合并的协作候选及私人审核意见只在本机维护，不随公开仓库发布；不自动覆盖推荐词字段。公开版保留V1.4正式基线及其组词例外。

## 纵向表

`bridge/character_progression.csv`按字形汇总首条目标记录、首条识字/写字记录和不同目标音；`pronunciation_progression.csv`按字形与明确音组汇总。`book_progression.csv`累计目标表字形和音组。缺少某类记录以空值表达。首条记录不等于正文首次、体系首次学习或学生掌握情况。

## 应用层

- 背诵：`scope`是范围整理，`explicit_recitation`与积累、古诗词诵读另表区分。只提供篇名/栏目和范围索引，不转载原题及原文。
- 园地：`scope=garden_column`为园地栏目，`adjacent_speaking_or_writing`为低段相邻编排口语交际/写话。`research_objective / suggested_activity`是本项目分析与建议，不是教材题目原文。

质量边界见[notes.md](notes.md)，目录见[小学部分](../README.md)。
