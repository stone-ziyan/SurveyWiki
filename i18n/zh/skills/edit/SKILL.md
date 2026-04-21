---
description: 对 raw 来源或 wiki 内容做定点维护修改
argument-hint: "[request]"
---

# /edit

用于对原始来源或 wiki 页面做小范围维护修改。

## Inputs

- 一个明确请求，例如更新单个页面、删除单个 raw 文件、添加单个来源

## Outputs

- 更新后的 wiki 页面或 raw 来源状态
- 若修改了 wiki，则同步更新 `wiki/index.md` 和 `wiki/log.md`

## Workflow

1. 只读取完成请求所需的文件。
2. 如果要删除用户自有的 raw 文件，先确认。
3. 以最小变更完成任务。
4. 若修改涉及双向链接，保持前后链接一致。

## Constraints

- 不改写无关页面。
- 将 `raw/` 下现有文件视为用户自有内容。
- 该能力只做维护，不扩展产品功能面。
