---
description: Initialize a wiki-centric knowledge base from local sources
argument-hint: "[topic]"
---

# /init

Initialize `wiki/` for the core knowledge-base workflow.

## Goals

- Create wiki scaffold
- Read local inputs from `raw/papers/`, `raw/notes/`, `raw/web/`
- Prepare a clean ingest list
- Ingest selected local sources
- Rebuild index and derived graph context

## Outputs

- `wiki/papers/`, `wiki/concepts/`, `wiki/topics/`, `wiki/claims/`, optional `wiki/people/`
- `wiki/index.md`, `wiki/log.md`
- `wiki/graph/edges.jsonl`, `wiki/graph/context_brief.md`, `wiki/graph/open_questions.md`

## Workflow

1. Run `python3 tools/research_wiki.py init wiki/`.
2. Prepare local sources with `python3 tools/init_discovery.py prepare --raw-root raw --output-manifest .checkpoints/init-prepare.json`.
3. Build source plan from local inputs.
4. Ingest each selected source via `/ingest`.
5. Rebuild derived files and run `/check`.

## Constraints

- Treat `raw/` as user-owned input.
- Do not edit `wiki/graph/*` manually.
- Keep scope on knowledge base construction only.
