from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "tools")
import init_discovery as disc  # noqa: E402


def test_prepare_inputs_creates_tmp_tex_for_pdf(tmp_path, monkeypatch):
    raw = tmp_path / "raw"
    for sub in ("papers", "notes", "web", "tmp", "discovered"):
        (raw / sub).mkdir(parents=True)
    (raw / "papers" / "seed.pdf").write_bytes(b"%PDF")
    monkeypatch.setattr(disc, "_extract_pdf_text", lambda _path: ("Adapter Tuning\nAbstract\nUseful summary.", []))

    manifest = disc.prepare_inputs(raw)
    paper = next(item for item in manifest["entries"] if item["source_kind"] == "paper")
    assert paper["canonical_ingest_path"].startswith("raw/tmp/papers/")
    assert paper["ingest_format"] == "tex"


def test_build_plan_is_local_only(tmp_path):
    raw = tmp_path / "raw"
    wiki = tmp_path / "wiki"
    for sub in ("papers", "notes", "web", "tmp", "discovered"):
        (raw / sub).mkdir(parents=True)
    (raw / "papers" / "seed.tex").write_text("\\title{Local Seed}\n", encoding="utf-8")

    plan = disc.build_plan("", raw, wiki)
    assert plan["mode"] == "seeded"
    assert plan["shortlist"][0]["origin"] == "user_local"
    assert not plan["errors"]


def test_fetch_from_plan_writes_local_sources_manifest(tmp_path):
    raw = tmp_path / "raw"
    for sub in ("papers", "notes", "web", "tmp", "discovered"):
        (raw / sub).mkdir(parents=True)
    plan_json = tmp_path / "plan.json"
    out_json = tmp_path / "sources.json"
    plan_json.write_text(json.dumps({
        "shortlist": [
            {"candidate_id": "raw/papers/a.tex", "title": "A", "path": "raw/papers/a.tex", "shortlist_rank": 1}
        ]
    }), encoding="utf-8")

    result = disc.fetch_from_plan(raw, plan_json, output_sources=out_json)
    assert result["sources"][0]["origin"] == "user_local"
    assert out_json.exists()
