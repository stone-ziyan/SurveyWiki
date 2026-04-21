---
description: 基于 wiki 证据回答问题并引用页面
argument-hint: <question>
---

# /ask

只基于 wiki 现有内容回答，并附带 `[[slug]]` 引用。

## 读取

- `wiki/graph/context_brief.md`
- `wiki/index.md`
- 相关 `papers/`、`concepts/`、`topics/`、`claims/`、可选 `people/`

## 输出

- 带引用的结构化回答
- 可选 crystallize 到 `wiki/outputs/{query-slug}.md`

## 约束

- 不得凭空补充 wiki 外事实
- 每个 `[[slug]]` 必须可解析到真实页面
