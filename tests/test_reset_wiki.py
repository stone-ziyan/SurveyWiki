import json
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = PROJECT_ROOT / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import reset_wiki as rw  # noqa: E402


@pytest.fixture
def project(tmp_path):
    wiki = tmp_path / "wiki"
    for d in rw.ENTITY_DIRS + ["graph", "outputs"]:
        (wiki / d).mkdir(parents=True)
        (wiki / d / ".gitkeep").touch()
    (wiki / "papers" / "p1.md").write_text("---\ntitle: P1\n---\n", encoding="utf-8")
    (wiki / "index.md").write_text("# stale index", encoding="utf-8")
    (wiki / "log.md").write_text("# SurveyWiki Log\n\n", encoding="utf-8")
    (wiki / "graph" / "edges.jsonl").write_text("", encoding="utf-8")

    raw = tmp_path / "raw"
    for sub in rw.RAW_SUBDIRS:
        (raw / sub).mkdir(parents=True)
        (raw / sub / ".gitkeep").touch()
    (raw / "papers" / "x.pdf").write_bytes(b"PDF")
    return tmp_path


def test_plan_lists_core_wiki_files(project):
    planned = rw.plan(project, ["wiki"])
    assert "wiki/papers/p1.md" in planned["delete_files"]
    assert "wiki/index.md" in planned["delete_files"]


def test_execute_raw_keeps_gitkeep(project):
    rw.execute(project, ["raw"])
    assert not (project / "raw" / "papers" / "x.pdf").exists()
    assert (project / "raw" / "papers" / ".gitkeep").exists()


def test_cli_dry_run(project):
    result = subprocess.run(
        [sys.executable, str(TOOLS_DIR / "reset_wiki.py"), "--scope", "wiki", "--project-root", str(project)],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    assert data["status"] == "plan"
