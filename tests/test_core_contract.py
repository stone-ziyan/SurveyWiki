import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = PROJECT_ROOT / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import research_wiki as rw  # noqa: E402
from _schemas import ENTITY_DIRS, VALID_EDGE_TYPES  # noqa: E402


def test_core_entity_dirs_contract():
    assert ENTITY_DIRS == ["papers", "concepts", "topics", "people", "claims"]


def test_core_edge_types_contract():
    assert VALID_EDGE_TYPES == {"extends", "contradicts", "supports", "derived_from"}


def test_log_header_uses_surveywiki():
    assert rw._initial_log() == "# SurveyWiki Log\n\n"
