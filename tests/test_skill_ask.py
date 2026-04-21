from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_ask_skill_mentions_outputs_crystallize():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "ask" / "SKILL.md").read_text(encoding="utf-8")
    assert "wiki/outputs" in content
    assert "[[slug]]" in content


def test_ask_skill_no_non_core_dirs():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "ask" / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "ideas/" not in content
    assert "experiments/" not in content
