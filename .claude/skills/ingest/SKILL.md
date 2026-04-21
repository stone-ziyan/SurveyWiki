---
description: Ingest one source into the wiki knowledge base
argument-hint: <local-path-or-url>
---

# /ingest

Ingest one source and write structured wiki entities.

## Outputs

- `wiki/papers/{slug}.md`
- Updated or new `wiki/concepts/{slug}.md`
- Updated or new `wiki/topics/{slug}.md`
- Updated or new `wiki/claims/{slug}.md`
- Optional `wiki/people/{slug}.md`
- Updated graph edges and index/log

## Required Behavior

- Generate deterministic slug
- Detect and avoid duplicate paper pages
- Prefer matching existing concepts/claims before creating new ones
- Maintain reverse links for key references
- Write graph edges only through `tools/research_wiki.py add-edge`

## Constraints

- Stay inside knowledge-base entities
- Do not write non-core artifacts outside the knowledge base
