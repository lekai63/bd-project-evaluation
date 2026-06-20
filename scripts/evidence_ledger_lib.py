#!/usr/bin/env python3

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


TOPICS = ("factbook", "research", "layers", "finance_and_deal", "final_report")
SOURCE_TYPES = (
    "local_structured",
    "local_primary",
    "official_web",
    "literature",
    "secondary",
    "inference",
)
DIRECTNESS = ("direct", "derived", "reconciled")


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def slugify(value: str) -> str:
    lowered = value.strip().lower()
    lowered = re.sub(r"\s+", "-", lowered)
    lowered = re.sub(r"[^0-9a-z\u4e00-\u9fff\-]+", "-", lowered)
    lowered = re.sub(r"-{2,}", "-", lowered)
    return lowered.strip("-") or "claim"


def derive_claim_id(topic: str, claim: str, source_ref: str) -> str:
    digest = hashlib.sha1(f"{topic}|{claim}|{source_ref}".encode("utf-8")).hexdigest()[:10]
    return f"{topic}-{slugify(claim)[:40]}-{digest}"


def load_ledger(path: Path) -> dict:
    if not path.exists():
        return {"claims": []}
    payload = json.loads(path.read_text(encoding="utf-8"))
    claims = payload.get("claims")
    if not isinstance(claims, list):
        raise ValueError("ledger must contain a top-level 'claims' list")
    return payload


def write_ledger(path: Path, payload: dict) -> None:
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def normalize_claim(raw_claim: dict, defaults: dict) -> dict:
    if not isinstance(raw_claim, dict):
        raise ValueError("each claim must be an object")

    merged = dict(defaults)
    merged.update(raw_claim)

    required = ("topic", "claim", "source_type", "source_ref", "directness")
    for field in required:
        if not merged.get(field):
            raise ValueError(f"missing required field: {field}")

    if "value" not in merged:
        raise ValueError("missing required field: value")

    if merged["topic"] not in TOPICS:
        raise ValueError(f"invalid topic: {merged['topic']}")
    if merged["source_type"] not in SOURCE_TYPES:
        raise ValueError(f"invalid source_type: {merged['source_type']}")
    if merged["directness"] not in DIRECTNESS:
        raise ValueError(f"invalid directness: {merged['directness']}")

    claim_id = merged.get("claim_id") or derive_claim_id(
        merged["topic"],
        merged["claim"],
        merged["source_ref"],
    )
    return {
        "claim_id": claim_id,
        "topic": merged["topic"],
        "claim": merged["claim"],
        "value": merged["value"],
        "source_type": merged["source_type"],
        "source_ref": merged["source_ref"],
        "accessed_at": merged.get("accessed_at") or now_iso(),
        "published_at": merged.get("published_at"),
        "directness": merged["directness"],
        "time_sensitive": bool(merged.get("time_sensitive", False)),
        "disputed": bool(merged.get("disputed", False)),
        "notes": merged.get("notes", ""),
    }


def upsert_claim(payload: dict, record: dict) -> str:
    claims = payload["claims"]
    for index, existing in enumerate(claims):
        if existing.get("claim_id") == record["claim_id"]:
            claims[index] = record
            claims.sort(key=lambda item: item.get("claim_id", ""))
            payload["claims"] = claims
            return "updated"

    claims.append(record)
    claims.sort(key=lambda item: item.get("claim_id", ""))
    payload["claims"] = claims
    return "created"
