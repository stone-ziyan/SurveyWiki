---
description: Query the wiki and answer with citations
argument-hint: <question>
---

# /ask

Answer questions using only wiki evidence.

## Reads

- `wiki/graph/context_brief.md`
- `wiki/index.md`
- Related pages under `papers/`, `concepts/`, `topics/`, `claims/`, optional `people/`

## Output

- Structured answer with `[[slug]]` citations
- Optional crystallization to `wiki/outputs/{query-slug}.md`

## Constraints

- Do not fabricate facts outside wiki content
- Every `[[slug]]` must resolve to an existing page
- Keep writes optional unless explicitly requested
