# 运行时页面模板（核心版）

以下模板仅覆盖 SurveyWiki 当前核心实体。

## `papers/{slug}.md`

```markdown
---
title: "<论文标题>"
slug: "<kebab-case-slug>"
tags: []
importance: "3"
---

# Summary
一段简要总结。

## Related
- [[related-concept-or-claim]]
```

## `concepts/{slug}.md`

```markdown
---
title: "<概念名>"
tags: []
maturity: "active"
key_papers: []
---

# Definition
概念定义。

## Related
- [[paper-slug]]
```

## `topics/{slug}.md`

```markdown
---
title: "<主题名>"
tags: []
---

# Overview
主题范围与边界。

## Related
- [[concept-slug]]
```

## `people/{slug}.md`

```markdown
---
name: "<人物名>"
tags: []
---

# Profile
人物简介。

## Key papers
- [[paper-slug]]
```

## `claims/{slug}.md`

```markdown
---
title: "<可验证断言>"
slug: "<kebab-case-slug>"
status: "proposed"
confidence: "0.5"
tags: []
source_papers: []
evidence: []
---

# Claim
明确、可验证的断言。

## Related
- [[paper-slug]]
```
