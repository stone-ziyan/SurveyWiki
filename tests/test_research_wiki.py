import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import research_wiki as rw  # noqa: E402


@pytest.fixture
def wiki(tmp_path):
    root = tmp_path / "wiki"
    rw.init_wiki(str(root))
    return root


def test_init_wiki_creates_core_dirs(wiki):
    for entity in rw.ENTITY_DIRS:
        assert (wiki / entity).is_dir()


def test_stats_are_core_only(wiki, capsys):
    capsys.readouterr()
    rw.get_stats(str(wiki), as_json=True)
    data = json.loads(capsys.readouterr().out)
    assert set(data.keys()) == {
        "papers", "concepts", "topics", "people", "claims",
        "claims_supported", "claims_challenged", "edges"
    }


def test_maturity_json_shape(wiki, capsys):
    capsys.readouterr()
    rw.get_maturity(str(wiki), as_json=True)
    data = json.loads(capsys.readouterr().out)
    assert set(data.keys()) == {"level", "papers", "claims", "edges", "graph_density", "coverage_score"}


def test_cli_stats_json(wiki):
    tool = Path(__file__).resolve().parent.parent / "tools" / "research_wiki.py"
    result = subprocess.run([sys.executable, str(tool), "stats", str(wiki), "--json"], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    assert data["papers"] == 0
