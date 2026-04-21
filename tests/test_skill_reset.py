from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_reset_skill_exists():
    assert (PROJECT_ROOT / "i18n" / "en" / "skills" / "reset" / "SKILL.md").exists()
    assert (PROJECT_ROOT / "i18n" / "zh" / "skills" / "reset" / "SKILL.md").exists()


def test_reset_skill_uses_reset_wiki_tool():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "reset" / "SKILL.md").read_text(encoding="utf-8")
    assert "reset_wiki.py" in content
    assert "--yes" in content


def test_reset_skill_requires_confirmation():
    content = (PROJECT_ROOT / "i18n" / "zh" / "skills" / "reset" / "SKILL.md").read_text(encoding="utf-8")
    assert "确认" in content
