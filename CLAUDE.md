# SurveyWiki — Runtime Schema (Core Edition)

This runtime file defines the knowledge-base-focused behavior for SurveyWiki.

## Product Surface

Primary commands:

- `/init`
- `/ingest`
- `/ask`
- `/check`

Optional maintenance commands:

- `/edit`
- `/setup`
- `/reset`

## Repository Mental Model

- `wiki/` is the product state
- `raw/` is user-owned source input
- `tools/` contains deterministic helpers
- `wiki/graph/` is derived state and must not be edited manually

## Core Entity Types

- `papers`
- `concepts`
- `topics`
- `claims`
- `people`

## Link Rules

Use Obsidian wikilinks:

```markdown
[[slug]]
```

Bidirectional integrity is required for key references:

- `concepts.key_papers -> papers` and reverse links in paper `Related`
- `claims.source_papers -> papers` and reverse links in paper `Related`
- `papers -> people` and reverse links in people `Key papers`

## Graph Rules

Valid edge types:

- `supports`
- `extends`
- `contradicts`
- `derived_from`

Manage graph files only through `tools/research_wiki.py`.

## Constraints

- Treat `raw/papers/`, `raw/notes/`, `raw/web/` as authoritative user inputs.
- Do not manually edit `wiki/graph/*`.
- Keep slug format lowercase and hyphen-separated.
- `index.md` is regenerated from entity directories.
- `log.md` is append-only.
