# 小学语文部分

本目录提供一至六年级十二册的小学语文结构化数据。它的核心是把识字表、写字表和词语表分开保存，再通过册次、单元和课次连接起来。

## 数据目录

```text
data/
  characters/  recognition_all.csv、writing_all.csv 及分册表
  words/       all_words.csv 及分册词语表
  units/       all_units.csv
  curriculum/ books.csv
docs/          字段说明、限制和版本规则
scripts/       query.py、check_characters.py
```

语文数据与英语知识库不同：目标字需要保留本课目标音、简释和两条推荐组词，这是本项目要解决的核心问题；这些字段是维护者的整理和判断，不是教材原文完整复制。

## 册次代码

数据代码使用 `1A`—`6A` 表示上册，`1B`—`6B` 表示下册。分册表中的 `edition_status` 区分“已归档新版”和“早期版/待正式版对照”。

## 质量边界

识字、写字、词语三类表不互相替代。推荐词不足时保留例外，不以异读、专名或生造组合凑数；已有资料首次出现在目标表中，不等于正文首次出现或学生已经掌握。当前数据经过项目主Agent整理和程序检查，但不是独立教师二审。

字段细节和已知限制见 [`docs/notes.md`](docs/notes.md)。
