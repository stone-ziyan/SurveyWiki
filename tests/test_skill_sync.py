from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

CORE_SKILLS = ["init", "ingest", "ask", "check", "edit", "setup", "reset"]


def test_checked_in_claude_skills_match_i18n_en_source():
    for name in CORE_SKILLS:
        source = (PROJECT_ROOT / "i18n" / "en" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        runtime = (PROJECT_ROOT / ".claude" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert runtime == source
