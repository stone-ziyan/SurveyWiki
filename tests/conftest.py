"""Language-aware pytest fixtures for skill tests."""

from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LANG_FILE = PROJECT_ROOT / ".claude" / ".current-lang"


def _current_lang() -> str:
    if LANG_FILE.exists():
        lang = LANG_FILE.read_text().strip()
        if lang in ("en", "zh"):
            return lang
    return "en"


@pytest.fixture(scope="session")
def current_lang() -> str:
    return _current_lang()
