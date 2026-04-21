from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_init_skill_is_present():
    assert (PROJECT_ROOT / "i18n" / "en" / "skills" / "init" / "SKILL.md").exists()


def test_init_skill_references_local_prepare_flow():
    content = (PROJECT_ROOT / "i18n" / "en" / "skills" / "init" / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "init_discovery.py prepare" in content
    assert "local sources" in content
    assert "worktree" not in content
