"""Single source of truth for SurveyWiki entity schemas.

Centralizes the constants that lint.py and research_wiki.py both need:
entity directories, valid edge types, required frontmatter fields per
entity, valid enum values, and safe defaults for `lint --fix`.

If you change anything here, also update the matching template comments
in `i18n/en/CLAUDE.md` and `i18n/zh/CLAUDE.md` (and re-run setup.sh).
The Cross-Reference table in those files is the human-facing spec; this
file is the machine-facing copy that the tools actually consume.
"""

from __future__ import annotations

# Core entity directories for the knowledge-base edition.
ENTITY_DIRS = [
    "papers", "concepts", "topics", "people", "claims",
]

# Typed graph edges (graph/edges.jsonl). New types must be added here AND
# documented in CLAUDE.md's graph/ section.
VALID_EDGE_TYPES = {
    "extends", "contradicts", "supports", "derived_from",
}

# Required frontmatter fields per entity type (lint.py reports a 🔴 if missing).
REQUIRED_FIELDS = {
    "papers": ["title", "slug", "tags", "importance"],
    "concepts": ["title", "tags", "maturity", "key_papers"],
    "topics": ["title", "tags"],
    "people": ["name", "tags"],
    "claims": ["title", "slug", "status", "confidence", "tags", "source_papers", "evidence"],
}

# Valid enum values per entity-qualified field. Format: "{entity}.{field}".
VALID_VALUES = {
    "papers.importance": {"1", "2", "3", "4", "5"},
    "concepts.maturity": {"stable", "active", "emerging", "deprecated"},
    "claims.status": {"proposed", "weakly_supported", "supported", "challenged", "deprecated"},
}

# Safe defaults for `lint --fix`. Only fields where a neutral default is
# reasonable. Note: `importance: "3"` and `confidence: "0.5"` are biased
# defaults for bulk-ingested wikis (3=field-standard, 0.5=coin-flip), but
# fixing that is a separate concern from centralizing the schema — see
# devlog for the discussion. Preserved as-is here.
FIELD_DEFAULTS = {
    "papers": {"tags": "[]", "importance": "3"},
    "concepts": {"tags": "[]", "maturity": "active", "key_papers": "[]"},
    "topics": {"tags": "[]"},
    "people": {"tags": "[]"},
    "claims": {"tags": "[]", "confidence": "0.5"},
}
