#!/usr/bin/env python3

import argparse
import json
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def safe_segment(value: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|]', "-", value.strip())
    cleaned = re.sub(r"\s+", "-", cleaned)
    cleaned = re.sub(r"-{2,}", "-", cleaned)
    return cleaned.strip("-") or "project"


def infer_mode(folder: Optional[str], query: Optional[str], mode: str) -> str:
    if mode != "auto":
        return mode
    if folder and query:
        return "hybrid"
    if folder:
        return "local_only"
    if query:
        return "web_only"
    return "local_only"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--output-root", default="bd-output")
    parser.add_argument("--folder")
    parser.add_argument("--query")
    parser.add_argument(
        "--mode",
        choices=["auto", "local_only", "web_only", "hybrid"],
        default="auto",
    )
    args = parser.parse_args()

    mode = infer_mode(args.folder, args.query, args.mode)
    project_dir = Path(args.output_root) / safe_segment(args.project_name)
    project_dir.mkdir(parents=True, exist_ok=True)

    for name in [
        "00_factbook",
        "10_research",
        "20_layers",
        "30_finance_and_deal",
        "40_final_report",
        "50_exports",
    ]:
        (project_dir / name).mkdir(exist_ok=True)

    manifest_path = project_dir / "manifest.json"
    manifest = {
        "run_id": str(uuid.uuid4()),
        "project_name": args.project_name,
        "mode": mode,
        "input": {
            "folder": os.path.abspath(args.folder) if args.folder else None,
            "query": args.query,
        },
        "artifacts": {
            "factbook": [],
            "research": [],
            "layers": [],
            "finance_and_deal": [],
            "final_report": [],
            "exports": [],
        },
        "decision": {
            "rating": None,
            "score": None,
            "recommendation": None,
        },
        "provenance": {
            "local_sources_used": [],
            "web_sources_used": [],
        },
        "export_status": {
            "docx": "not_started",
            "pdf": "not_requested",
        },
        "export_errors": {
            "docx": None,
            "pdf": None,
        },
        "updated_at": now_iso(),
    }

    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(str(project_dir.resolve()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
