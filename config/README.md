# Configuration Templates

This directory only contains the configuration templates required by the core
SurveyWiki edition.

## Files

### `.env.example`

Optional local environment values. Copy it to the project root:

```bash
cp config/.env.example .env
```

The core edition can run without adding extra keys. Keep `.env` if you want a
single place for optional runtime configuration.

### `settings.local.json.example`

Claude Code local permission template. Copy it to `.claude/`:

```bash
mkdir -p .claude
cp config/settings.local.json.example .claude/settings.local.json
```

This file is enough for the retained core helpers such as `research_wiki.py`,
`init_discovery.py`, `lint.py`, and `reset_wiki.py`.

## No Remote Or Review Config

This edition does not ship remote GPU, external review, or paper submission
configuration. Those files were intentionally removed to keep the repository
focused on the knowledge-base workflow.
