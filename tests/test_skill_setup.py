from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_setup_skill_exists():
    assert (PROJECT_ROOT / "i18n" / "en" / "skills" / "setup" / "SKILL.md").exists()
    assert (PROJECT_ROOT / "i18n" / "zh" / "skills" / "setup" / "SKILL.md").exists()


def test_setup_skill_is_core_scoped():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "/init -> /ingest -> /ask -> /check" in content
    assert "deepxiv" not in content
    assert "review llm" not in content
