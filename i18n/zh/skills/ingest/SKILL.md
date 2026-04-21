---
description: 消化单个来源并写入 wiki 知识库
argument-hint: <local-path-or-url>
---

# /ingest

将单个来源转为结构化 wiki 页面。

## 输出

- `wiki/papers/{slug}.md`
- 更新/新增 `wiki/concepts/{slug}.md`
- 更新/新增 `wiki/topics/{slug}.md`
- 更新/新增 `wiki/claims/{slug}.md`
- 可选 `wiki/people/{slug}.md`
- 更新图谱、index、log

## 要求

- 优先匹配已有 concept/claim，避免重复创建
- 保持关键反向链接完整
- 图谱边只通过 `tools/research_wiki.py add-edge` 写入
