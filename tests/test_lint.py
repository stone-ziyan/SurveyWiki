from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import lint as lint_mod  # noqa: E402


def _write_page(wiki_dir: Path, entity_type: str, slug: str, frontmatter_lines: list[str], body: str = "") -> None:
    path = wiki_dir / entity_type / f"{slug}.md"
    path.write_text(f"---\n" + "\n".join(frontmatter_lines) + f"\n---\n\n{body}", encoding="utf-8")


def test_missing_core_field(tmp_path):
    for d in ["papers", "concepts", "topics", "people", "claims", "graph"]:
        (tmp_path / d).mkdir()
    (tmp_path / "graph" / "edges.jsonl").write_text("", encoding="utf-8")
    _write_page(tmp_path, "papers", "p1", ['title: "P1"', 'slug: p1', 'tags: [ml]'])
    issues = lint_mod.lint(tmp_path)
    assert any("importance" in issue.message for issue in issues)


def test_claim_confidence_range(tmp_path):
    for d in ["papers", "concepts", "topics", "people", "claims", "graph"]:
        (tmp_path / d).mkdir()
    (tmp_path / "graph" / "edges.jsonl").write_text("", encoding="utf-8")
    _write_page(tmp_path, "claims", "c1", [
        'title: "C1"', 'slug: c1', 'status: proposed', 'confidence: 2.0',
        'tags: [ml]', 'source_papers: [p1]', 'evidence: []'
    ])
    issues = lint_mod.lint(tmp_path)
    assert any("confidence" in issue.message for issue in issues)
