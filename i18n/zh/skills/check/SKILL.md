---
description: 校验 wiki 结构健康与一致性
---

# /check

针对核心知识库模型运行确定性检查。

## 检查项

- frontmatter 必填字段
- broken wikilinks
- orphan pages
- 枚举值/范围合法性
- 双向引用对称性
- graph edges 合法性与悬空引用

## 常用命令

- 只报告：`python3 tools/lint.py --wiki-dir wiki/ --json`
- 自动修复：`python3 tools/lint.py --wiki-dir wiki/ --fix --json`

## 约束

- 不修改 `raw/`
- 不手工修改 `wiki/graph/*`
