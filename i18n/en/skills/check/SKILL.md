---
description: Validate wiki structural health and consistency
---

# /check

Run deterministic checks for the core knowledge-base model.

## Checks

- Missing required frontmatter fields
- Broken wikilinks
- Orphan pages
- Enum/range validation
- Cross-reference asymmetry
- Graph edge validity and dangling nodes

## Commands

- Report only: `python3 tools/lint.py --wiki-dir wiki/ --json`
- Auto-fix deterministic issues: `python3 tools/lint.py --wiki-dir wiki/ --fix --json`

## Constraints

- Do not modify `raw/`
- Do not manually edit `wiki/graph/*`
- Prefer report mode unless user requests fix mode
