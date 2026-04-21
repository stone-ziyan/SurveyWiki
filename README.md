# SurveyWiki

SurveyWiki is a wiki-centric research knowledge base built around local sources, deterministic tooling, and a small command surface.

The project is designed for developers who want a reproducible workflow for turning papers, notes, and web captures into a structured knowledge graph backed by Markdown files.

## Overview

SurveyWiki exposes one primary loop:

`/init -> /ingest -> /ask -> /check`

Supporting maintenance commands:

- `/edit`
- `/setup`
- `/reset`

The repository keeps product state in `wiki/`, treats `raw/` as user-owned input, and uses `tools/` for deterministic operations such as indexing, linting, graph maintenance, and reset logic.

## Core Capabilities

- Initialize a knowledge-base workspace from local source material.
- Ingest individual sources into structured wiki entities.
- Query the wiki with page-level citations.
- Validate links, metadata, and graph consistency.
- Keep runtime rules and generated skill files synchronized across languages.

## Architecture

SurveyWiki follows a file-first architecture.

- `raw/` stores authoritative source inputs.
- `wiki/` stores the working knowledge base and derived graph files.
- `tools/` implements deterministic Python helpers.
- `i18n/` stores localized runtime and skill sources.
- `.claude/skills/` contains the active runtime copies consumed by Claude Code.

Core entity types:

- `papers`
- `concepts`
- `topics`
- `people`
- `claims`

Core graph edge types:

- `supports`
- `extends`
- `contradicts`
- `derived_from`

## Quick Start

Prerequisites:

- Python 3.9+
- Node.js 18+
- Claude Code CLI

```bash
git clone <your-repository-url>
cd <your-project-directory>
npm install -g @anthropic-ai/claude-code
claude login
chmod +x setup.sh
./setup.sh
```

Start the runtime:

```bash
claude
```

Typical first command:

```text
/init [topic]
```

## Workflow

### 1. Initialize

Use `/init` to create the wiki scaffold and prepare local inputs from `raw/papers/`, `raw/notes/`, and `raw/web/`.

### 2. Ingest

Use `/ingest` to convert one source into structured wiki pages and graph edges.

### 3. Query

Use `/ask` to answer questions from existing wiki content with `[[slug]]` citations.

### 4. Validate

Use `/check` to run structural validation on the current wiki state.

## Repository Layout

```text
<project-root>/
├── wiki/
│   ├── papers/
│   ├── concepts/
│   ├── topics/
│   ├── people/
│   ├── claims/
│   ├── outputs/
│   ├── graph/
│   ├── index.md
│   └── log.md
├── raw/
│   ├── papers/
│   ├── notes/
│   └── web/
├── tools/
├── i18n/
└── tests/
```

## Development

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest tests/ -v
```

If you update runtime or skill content under `i18n/`, re-run setup to refresh the active `.claude/skills/` copies.

## Design Constraints

- `raw/` is treated as user-owned input.
- `wiki/graph/` is derived state and should not be edited manually.
- Runtime rules must stay aligned with `tools/_schemas.py`.
- Internal references use Obsidian-style wikilinks: `[[slug]]`.

## License

MIT
