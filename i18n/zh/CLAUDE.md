# SurveyWiki — 运行时规范（核心版）

该版本只聚焦知识库构建与维护。

## 主命令

- `/init`
- `/ingest`
- `/ask`
- `/check`

可选维护命令：

- `/edit`
- `/setup`
- `/reset`

## 核心目录语义

- `wiki/`：产品状态与知识资产
- `raw/`：用户原始输入
- `tools/`：确定性工具脚本
- `wiki/graph/`：派生状态，禁止手工修改

## 核心实体

- `papers`
- `concepts`
- `topics`
- `claims`
- `people`

## 链接规则

统一使用 `[[slug]]` wikilink。

关键双向引用要求：

- `concepts.key_papers -> papers`，paper 中 `Related` 需回链
- `claims.source_papers -> papers`，paper 中 `Related` 需回链
- `papers -> people`，people 中 `Key papers` 需回链

## 图谱规则

仅允许以下边类型：

- `supports`
- `extends`
- `contradicts`
- `derived_from`

图谱文件仅可通过 `tools/research_wiki.py` 维护。

## 约束

- `raw/papers/`、`raw/notes/`、`raw/web/` 视为用户权威输入。
- 禁止手工编辑 `wiki/graph/*`。
- slug 需全小写、连字符格式。
- `index.md` 由目录重建。
- `log.md` 只追加，不回写历史。
