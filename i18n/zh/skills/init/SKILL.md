---
description: 从本地资料初始化 wiki 知识库
argument-hint: "[topic]"
---

# /init

用于创建核心知识库闭环，不包含研究流水线编排。

## 目标

- 初始化 `wiki/` 结构
- 读取 `raw/papers/`、`raw/notes/`、`raw/web/`
- 生成可 ingest 的来源清单
- 执行 ingest 并重建索引与派生上下文

## 输出

- `wiki/papers/`、`wiki/concepts/`、`wiki/topics/`、`wiki/claims/`、可选 `wiki/people/`
- `wiki/index.md`、`wiki/log.md`
- `wiki/graph/*`

## 约束

- `raw/` 视为用户输入，禁止覆盖
- `wiki/graph/*` 只允许通过工具脚本维护
