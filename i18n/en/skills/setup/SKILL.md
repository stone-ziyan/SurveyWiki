---
description: Inspect local setup status for the core SurveyWiki edition
---

# /setup

Review the current local setup status for the core knowledge-base workflow.

## Inputs

- Reads `.env` if present
- Reads `.claude/.current-lang` if present
- Reads local setup files only

## Outputs

- A summary of configured and missing local setup pieces
- Recommended next steps for the core workflow

## Wiki Interaction

### Reads
- None

### Writes
- None

## Workflow

1. Check whether `.env` exists and which optional keys are set.
2. Check whether `.claude/settings.local.json` exists.
3. Check the active language if `.claude/.current-lang` exists.
4. Report status without mutating files.

## Constraints

- Do not rewrite `.env`.
- Do not depend on removed review or experiment services.
- Keep guidance focused on `/init -> /ingest -> /ask -> /check`.

## Error Handling

- If `.env` is missing, report that setup is incomplete and point the user to `setup.sh` or `setup.ps1`.
- If `.claude/` is missing, report that Claude Code runtime files have not been initialized.

## Dependencies

- `.env`
- `.claude/settings.local.json`
- `setup.sh`
- `setup.ps1`
