# Runtime Page Templates (Core)

Use these templates for the core SurveyWiki entities only.

## `papers/{slug}.md`

```markdown
---
title: "<Paper title>"
slug: "<kebab-case-slug>"
tags: []
importance: "3"
---

# Summary
One short paragraph.

## Related
- [[related-concept-or-claim]]
```

## `concepts/{slug}.md`

```markdown
---
title: "<Concept name>"
tags: []
maturity: "active"
key_papers: []
---

# Definition
Core definition.

## Related
- [[paper-slug]]
```

## `topics/{slug}.md`

```markdown
---
title: "<Topic name>"
tags: []
---

# Overview
Topic scope and boundaries.

## Related
- [[concept-slug]]
```

## `people/{slug}.md`

```markdown
---
name: "<Person name>"
tags: []
---

# Profile
Short profile.

## Key papers
- [[paper-slug]]
```

## `claims/{slug}.md`

```markdown
---
title: "<Claim statement>"
slug: "<kebab-case-slug>"
status: "proposed"
confidence: "0.5"
tags: []
source_papers: []
evidence: []
---

# Claim
Precise and testable statement.

## Related
- [[paper-slug]]
```
