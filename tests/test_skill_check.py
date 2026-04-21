from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_check_skill_mentions_core_checks():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "check" / "SKILL.md").read_text(encoding="utf-8")
    for token in ("Missing required frontmatter fields", "Broken wikilinks", "Graph edge validity"):
        assert token in content


def test_check_skill_no_experiment_language():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "check" / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "experiment" not in content
    assert "idea" not in content
