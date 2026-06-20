#!/usr/bin/env python3

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List


SECTIONS = {
    "factbook": "00_factbook",
    "research": "10_research",
    "layers": "20_layers",
    "finance_and_deal": "30_finance_and_deal",
    "final_report": "40_final_report",
    "exports": "50_exports",
}

ALLOWED_EXTENSIONS = {".md", ".json", ".docx", ".pdf", ".txt"}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def collect_files(run_dir: Path, section_dir: str) -> List[str]:
    root = run_dir / section_dir
    if not root.exists():
        return []
    files = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS:
            files.append(str(path.relative_to(run_dir)))
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir")
    parser.add_argument("--manifest")
    parser.add_argument("--rating")
    parser.add_argument("--score", type=float)
    parser.add_argument("--recommendation")
    parser.add_argument("--pdf-status", choices=["not_requested", "requested", "success", "failed"])
    parser.add_argument("--docx-status", choices=["not_started", "success", "failed"])
    parser.add_argument("--pdf-error")
    parser.add_argument("--docx-error")
    parser.add_argument("--add-local-source", action="append", default=[])
    parser.add_argument("--add-web-source", action="append", default=[])
    args = parser.parse_args()

    run_dir = Path(args.run_dir).resolve()
    manifest_path = Path(args.manifest).resolve() if args.manifest else run_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    manifest.setdefault("artifacts", {})
    manifest.setdefault("decision", {})
    manifest.setdefault("provenance", {})
    manifest.setdefault("export_status", {})
    manifest.setdefault("export_errors", {})
    manifest["decision"].setdefault("rating", None)
    manifest["decision"].setdefault("score", None)
    manifest["decision"].setdefault("recommendation", None)
    manifest["provenance"].setdefault("local_sources_used", [])
    manifest["provenance"].setdefault("web_sources_used", [])
    manifest["export_status"].setdefault("docx", "not_started")
    manifest["export_status"].setdefault("pdf", "not_requested")
    manifest["export_errors"].setdefault("docx", None)
    manifest["export_errors"].setdefault("pdf", None)

    for key, section_dir in SECTIONS.items():
        manifest["artifacts"][key] = collect_files(run_dir, section_dir)

    if args.rating is not None:
        manifest["decision"]["rating"] = args.rating
    if args.score is not None:
        manifest["decision"]["score"] = args.score
    if args.recommendation is not None:
        manifest["decision"]["recommendation"] = args.recommendation
    if args.pdf_status is not None:
        manifest["export_status"]["pdf"] = args.pdf_status
        if args.pdf_status == "success" and args.pdf_error is None:
            manifest["export_errors"]["pdf"] = None
    if args.docx_status is not None:
        manifest["export_status"]["docx"] = args.docx_status
        if args.docx_status == "success" and args.docx_error is None:
            manifest["export_errors"]["docx"] = None
    if args.pdf_error is not None:
        manifest["export_errors"]["pdf"] = args.pdf_error or None
    if args.docx_error is not None:
        manifest["export_errors"]["docx"] = args.docx_error or None

    local = set(manifest["provenance"].get("local_sources_used", []))
    web = set(manifest["provenance"].get("web_sources_used", []))
    local.update(args.add_local_source)
    web.update(args.add_web_source)
    manifest["provenance"]["local_sources_used"] = sorted(local)
    manifest["provenance"]["web_sources_used"] = sorted(web)
    manifest["updated_at"] = now_iso()

    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(str(manifest_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
