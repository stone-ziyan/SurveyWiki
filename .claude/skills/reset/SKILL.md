---
description: Reset local project state for the core knowledge-base workflow
argument-hint: "--scope wiki|raw|log|checkpoints|all"
---

# /reset

Reset local state when you need a clean restart.

## Inputs

- `--scope` required: `wiki`, `raw`, `log`, `checkpoints`, or `all`

## Outputs

- A dry-run deletion plan
- Deleted or reset local files after explicit confirmation

## Wiki Interaction

### Reads
- `wiki/`
- `raw/`

### Writes
- Deletes or resets files under `wiki/`, `raw/`, and local checkpoints

## Workflow

1. Run `python3 tools/reset_wiki.py --scope <scope>` to inspect the plan.
2. Ask for explicit confirmation.
3. Run `python3 tools/reset_wiki.py --scope <scope> --yes` only after approval.
4. If `log` was not reset, append a reset entry with `tools/research_wiki.py log`.

## Constraints

- Never skip confirmation.
- Warn clearly when `raw/` is included.
- Do not touch `tools/`, `i18n/`, or git state.

## Error Handling

- If scope is invalid, list valid scopes and stop.
- If directories are missing, report the problem and stop safely.

## Dependencies

- `tools/reset_wiki.py`
- `tools/research_wiki.py`
