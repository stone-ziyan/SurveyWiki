---
description: Make targeted maintenance edits to raw sources or wiki content
argument-hint: "[request]"
---

# /edit

Apply focused maintenance changes to raw inputs or wiki pages.

## Inputs

- A concrete request such as updating one page, removing one raw file, or adding one source

## Outputs

- Updated wiki pages or raw-source inventory
- Updated `wiki/index.md` and `wiki/log.md` when wiki content changes

## Workflow

1. Read only the files necessary for the requested change.
2. If deleting user-owned raw files, confirm first.
3. Apply the smallest valid change.
4. Keep bidirectional wiki links consistent when editing linked entities.

## Constraints

- Do not rewrite unrelated pages.
- Treat existing files under `raw/` as user-owned.
- Keep this skill scoped to maintenance, not feature expansion.
