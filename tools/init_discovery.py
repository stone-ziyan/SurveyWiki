#!/usr/bin/env python3
"""Local-only source preparation helper for the core /init workflow.

This edition no longer performs external paper discovery. The tool keeps the
same high-level command shape used by /init, but every command operates only on
local sources under raw/.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import Any

from research_wiki import slugify

try:
    import fitz

    HAS_PYMUPDF = True
except ImportError:
    fitz = None
    HAS_PYMUPDF = False

TEXT_SUFFIXES = {".md", ".txt", ".html", ".htm"}
PAPER_SUFFIXES = {".tex", ".pdf", ".zip"}


def _project_root(raw_root: Path) -> Path:
    return raw_root.resolve().parent


def _relative_to_project(path: Path, raw_root: Path) -> str:
    return str(path.resolve().relative_to(_project_root(raw_root)))


def _resolve_project_path(raw_root: Path, rel_path: str) -> Path:
    return _project_root(raw_root) / rel_path


def _read_text(path: Path, limit: int = 20000) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:limit]
    except OSError:
        return ""


def _write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _extract_pdf_text(path: Path) -> tuple[str, list[str]]:
    if not HAS_PYMUPDF:
        return "", ["PyMuPDF unavailable; PDF text extraction skipped"]
    warnings: list[str] = []
    try:
        doc = fitz.open(path)
    except Exception as exc:
        return "", [f"PDF open failed: {exc}"]
    try:
        text = "\n".join(page.get_text("text") for page in doc)
    finally:
        doc.close()
    if not text.strip():
        warnings.append("PDF text extraction produced empty text")
    return text, warnings


def _guess_title_from_tex(text: str, fallback: str) -> str:
    match = re.search(r"\\title\{(.+?)\}", text, re.DOTALL)
    if match:
        return re.sub(r"\s+", " ", match.group(1)).strip() or fallback
    return fallback


def _guess_title_from_text(text: str, fallback: str) -> str:
    for raw_line in text.splitlines():
        line = raw_line.strip().strip("#").strip()
        if len(line) >= 8:
            return re.sub(r"\s+", " ", line)[:200]
    return fallback


def _guess_local_title(path: Path) -> str:
    fallback = path.stem.replace("_", " ").replace("-", " ").strip() or "Untitled"
    suffix = path.suffix.lower()
    if suffix == ".tex":
        return _guess_title_from_tex(_read_text(path, 4000), fallback)
    if suffix in TEXT_SUFFIXES:
        return _guess_title_from_text(_read_text(path, 4000), fallback)
    return fallback


def _extract_abstract_excerpt(text: str, limit: int = 1200) -> str:
    if not text.strip():
        return ""
    match = re.search(
        r"(?is)(?:^|\n)\s*(?:abstract|摘要)\s*[:：]?\s*(.+?)(?:\n\s*(?:1\.?|introduction|引言)\b|\Z)",
        text,
    )
    if match:
        return re.sub(r"\s+", " ", match.group(1)).strip()[:limit]
    return re.sub(r"\s+", " ", text).strip()[:limit]


def _scan_paper_dir(path: Path) -> Path | None:
    tex_files = sorted(path.rglob("*.tex"))
    if tex_files:
        return tex_files[0]
    pdf_files = sorted(path.rglob("*.pdf"))
    if pdf_files:
        return pdf_files[0]
    return None


def _is_archive(path: Path) -> bool:
    lower = path.name.lower()
    return lower.endswith(".tar.gz") or lower.endswith(".tgz") or path.suffix.lower() == ".zip"


def _extract_archive(path: Path, raw_root: Path) -> tuple[Path | None, list[str]]:
    out_dir = _resolve_project_path(raw_root, f"raw/tmp/papers/{slugify(path.stem)}")
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    warnings: list[str] = []
    try:
        if path.name.lower().endswith((".tar.gz", ".tgz")):
            with tarfile.open(path, "r:*") as archive:
                archive.extractall(out_dir)
        else:
            with zipfile.ZipFile(path) as archive:
                archive.extractall(out_dir)
    except Exception as exc:
        return None, [f"archive extraction failed: {exc}"]
    entry = _scan_paper_dir(out_dir)
    if not entry:
        warnings.append("archive extracted but no tex/pdf file was found")
    return entry, warnings


def _prepare_paper_entry(path: Path, raw_root: Path) -> dict[str, Any]:
    source_rel = _relative_to_project(path, raw_root)
    title = _guess_local_title(path)
    canonical_path = source_rel
    prepared_path = None
    ingest_format = path.suffix.lower().lstrip(".")
    original_format = ingest_format
    abstract_excerpt = ""
    warnings: list[str] = []

    if path.is_dir():
        resolved = _scan_paper_dir(path)
        if resolved:
            path = resolved
            source_rel = _relative_to_project(path, raw_root)
            canonical_path = source_rel
            ingest_format = path.suffix.lower().lstrip(".")
            original_format = "directory"
            title = _guess_local_title(path)
        else:
            warnings.append("paper directory contains no tex/pdf file")

    if path.suffix.lower() == ".pdf":
        pdf_text, pdf_warnings = _extract_pdf_text(path)
        warnings.extend(pdf_warnings)
        abstract_excerpt = _extract_abstract_excerpt(pdf_text)
        if pdf_text.strip():
            out_path = _resolve_project_path(raw_root, f"raw/tmp/papers/{slugify(title)}.tex")
            _write_text(out_path, f"\\title{{{title}}}\n\n\\begin{{abstract}}\n{abstract_excerpt}\n\\end{{abstract}}\n")
            prepared_path = _relative_to_project(out_path, raw_root)
            canonical_path = prepared_path
            ingest_format = "tex"

    elif path.suffix.lower() == ".tex":
        text = _read_text(path)
        abstract_excerpt = _extract_abstract_excerpt(text)

    elif _is_archive(path):
        extracted, archive_warnings = _extract_archive(path, raw_root)
        warnings.extend(archive_warnings)
        original_format = "archive"
        if extracted:
            canonical_path = _relative_to_project(extracted, raw_root)
            prepared_path = canonical_path
            ingest_format = extracted.suffix.lower().lstrip(".") or "directory"
            title = _guess_local_title(extracted)
            abstract_excerpt = _extract_abstract_excerpt(_read_text(extracted))

    return {
        "source_kind": "paper",
        "source_path": source_rel,
        "title": title,
        "prepared_path": prepared_path,
        "canonical_ingest_path": canonical_path,
        "ingest_format": ingest_format,
        "original_format": original_format,
        "abstract_excerpt": abstract_excerpt,
        "warnings": warnings,
    }


def _prepare_text_entry(path: Path, raw_root: Path, kind: str) -> dict[str, Any]:
    source_rel = _relative_to_project(path, raw_root)
    text = _read_text(path)
    title = _guess_local_title(path)
    canonical_path = source_rel
    prepared_path = None
    if text.strip():
        out_path = _resolve_project_path(raw_root, f"raw/tmp/{kind}/{slugify(title)}.md")
        _write_text(out_path, text)
        prepared_path = _relative_to_project(out_path, raw_root)
        canonical_path = prepared_path
    return {
        "source_kind": kind,
        "source_path": source_rel,
        "title": title,
        "prepared_path": prepared_path,
        "canonical_ingest_path": canonical_path,
        "translated_to_english": False,
        "warnings": [],
    }


def prepare_inputs(raw_root: Path) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    seen_titles: dict[str, dict[str, Any]] = {}

    papers_root = raw_root / "papers"
    for path in sorted(papers_root.iterdir() if papers_root.exists() else []):
        if path.name.startswith("."):
            continue
        if not path.is_dir() and path.suffix.lower() not in PAPER_SUFFIXES:
            continue
        entry = _prepare_paper_entry(path, raw_root)
        key = re.sub(r"\s+", " ", entry["title"].strip().lower())
        if key in seen_titles:
            seen_titles[key]["warnings"].append(f"duplicate local source skipped: {entry['source_path']}")
            continue
        seen_titles[key] = entry
        entries.append(entry)

    for kind in ("notes", "web"):
        source_dir = raw_root / kind
        for path in sorted(source_dir.iterdir() if source_dir.exists() else []):
            if path.name.startswith(".") or path.suffix.lower() not in TEXT_SUFFIXES | {".tex"}:
                continue
            entries.append(_prepare_text_entry(path, raw_root, kind))

    return {
        "raw_root": str(raw_root),
        "prepared_root": _relative_to_project(raw_root / "tmp", raw_root),
        "entries": entries,
    }


def _load_prepare_manifest(path: Path | None) -> dict[str, Any] | None:
    if not path or not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def build_plan(topic: str, raw_root: Path, wiki_root: Path,
               prepared_manifest: dict[str, Any] | None = None) -> dict[str, Any]:
    manifest = prepared_manifest or prepare_inputs(raw_root)
    shortlist = []
    notes_web = {"keywords": [], "topic": topic, "sources": []}

    for entry in manifest.get("entries", []):
        if entry["source_kind"] == "paper":
            shortlist.append({
                "candidate_id": entry["canonical_ingest_path"],
                "title": entry["title"],
                "path": entry["canonical_ingest_path"],
                "user_owned": True,
                "origin": "user_local",
                "shortlist_rank": len(shortlist) + 1,
            })
        else:
            notes_web["sources"].append(entry["canonical_ingest_path"])
            notes_web["keywords"].extend(re.findall(r"[A-Za-z0-9_-]{4,}", entry["title"].lower()))

    mode = "seeded" if shortlist else "bootstrap"
    errors = []
    if mode == "bootstrap" and not topic and not notes_web["sources"]:
        errors.append({"source": "planner", "message": "no local inputs found for init"})

    return {
        "topic": topic,
        "mode": mode,
        "raw_root": str(raw_root),
        "wiki_root": str(wiki_root),
        "prepared_manifest": manifest.get("prepared_root"),
        "local_papers": shortlist,
        "notes_web": notes_web,
        "shortlist": shortlist,
        "candidates": shortlist,
        "warnings": [],
        "errors": errors,
    }


def fetch_from_plan(raw_root: Path, plan_json: Path,
                    output_sources: Path | None = None,
                    prepared_manifest_json: Path | None = None,
                    selected_ids: list[str] | None = None) -> dict[str, Any]:
    plan = json.loads(plan_json.read_text(encoding="utf-8"))
    manifest = _load_prepare_manifest(prepared_manifest_json)
    selected = set(selected_ids or [])
    sources = []
    for item in plan.get("shortlist", []):
        if selected and item["candidate_id"] not in selected:
            continue
        sources.append({
            "candidate_id": item["candidate_id"],
            "title": item["title"],
            "canonical_ingest_path": item["path"],
            "origin": "user_local",
            "shortlist_rank": item["shortlist_rank"],
            "prepared_path": item["path"] if str(item["path"]).startswith("raw/tmp/") else None,
        })
    result = {
        "raw_root": str(raw_root),
        "prepared_manifest": manifest.get("prepared_root") if manifest else None,
        "sources": sources,
    }
    if output_sources:
        output_sources.parent.mkdir(parents=True, exist_ok=True)
        output_sources.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def download_to_discovered(raw_root: Path, arxiv_id: str, title: str,
                           candidate_id: str | None = None) -> dict[str, Any]:
    return {
        "status": "disabled",
        "message": "external download is not supported in this setup",
        "candidate_id": candidate_id or arxiv_id,
        "title": title,
        "raw_root": str(raw_root),
    }


def _print_json(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Local-only init source preparation helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_prepare = sub.add_parser("prepare")
    p_prepare.add_argument("--raw-root", default="raw")
    p_prepare.add_argument("--output-manifest", required=True)

    p_plan = sub.add_parser("plan")
    p_plan.add_argument("--topic", default="")
    p_plan.add_argument("--raw-root", default="raw")
    p_plan.add_argument("--wiki-root", default="wiki")
    p_plan.add_argument("--prepared-manifest")
    p_plan.add_argument("--output-plan")

    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("--raw-root", default="raw")
    p_fetch.add_argument("--plan-json", required=True)
    p_fetch.add_argument("--prepared-manifest")
    p_fetch.add_argument("--output-sources")
    p_fetch.add_argument("--id", action="append", default=[])

    p_download = sub.add_parser("download")
    p_download.add_argument("--raw-root", default="raw")
    p_download.add_argument("--arxiv-id", required=True)
    p_download.add_argument("--title", required=True)
    p_download.add_argument("--candidate-id")

    args = parser.parse_args()

    if args.command == "prepare":
        manifest = prepare_inputs(Path(args.raw_root))
        out = Path(args.output_manifest)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        _print_json(manifest)
        return

    if args.command == "plan":
        prepared_manifest = _load_prepare_manifest(Path(args.prepared_manifest)) if args.prepared_manifest else None
        plan = build_plan(args.topic, Path(args.raw_root), Path(args.wiki_root), prepared_manifest=prepared_manifest)
        if args.output_plan:
            out = Path(args.output_plan)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
        _print_json(plan)
        return

    if args.command == "fetch":
        result = fetch_from_plan(
            Path(args.raw_root),
            Path(args.plan_json),
            output_sources=Path(args.output_sources) if args.output_sources else None,
            prepared_manifest_json=Path(args.prepared_manifest) if args.prepared_manifest else None,
            selected_ids=args.id,
        )
        _print_json(result)
        return

    result = download_to_discovered(
        Path(args.raw_root),
        args.arxiv_id,
        args.title,
        candidate_id=args.candidate_id,
    )
    _print_json(result)


if __name__ == "__main__":
    main()
