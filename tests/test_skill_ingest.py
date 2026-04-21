from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_ingest_skill_mentions_core_entities():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "ingest" / "SKILL.md").read_text(encoding="utf-8")
    for token in ("wiki/papers", "wiki/concepts", "wiki/topics", "wiki/claims"):
        assert token in content


def test_ingest_skill_no_fetch_tools():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "ingest" / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "fetch_s2.py" not in content
    assert "fetch_deepxiv.py" not in content
