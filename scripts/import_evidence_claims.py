#!/usr/bin/env python3

import argparse
import json
from pathlib import Path

from evidence_ledger_lib import (
    DIRECTNESS,
    SOURCE_TYPES,
    TOPICS,
    load_ledger,
    normalize_claim,
    upsert_claim,
    write_ledger,
)


def extract_claims(payload):
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        if isinstance(payload.get("critical_claims"), list):
            return payload["critical_claims"]
        if isinstance(payload.get("claims"), list):
            return payload["claims"]
    raise ValueError("claims payload must be a list or an object with 'critical_claims' or 'claims'")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger_path")
    parser.add_argument("claims_path")
    parser.add_argument("--default-topic", choices=TOPICS)
    parser.add_argument("--default-source-type", choices=SOURCE_TYPES)
    parser.add_argument("--default-source-ref")
    parser.add_argument("--default-directness", choices=DIRECTNESS)
    parser.add_argument("--default-accessed-at")
    parser.add_argument("--default-published-at")
    parser.add_argument("--default-time-sensitive", action="store_true")
    parser.add_argument("--default-disputed", action="store_true")
    parser.add_argument("--default-notes")
    args = parser.parse_args()

    ledger_path = Path(args.ledger_path)
    claims_path = Path(args.claims_path)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)

    payload = load_ledger(ledger_path)
    claim_payload = json.loads(claims_path.read_text(encoding="utf-8"))
    raw_claims = extract_claims(claim_payload)
    defaults = {
        "topic": args.default_topic,
        "source_type": args.default_source_type,
        "source_ref": args.default_source_ref,
        "directness": args.default_directness,
        "accessed_at": args.default_accessed_at,
        "published_at": args.default_published_at,
        "time_sensitive": args.default_time_sensitive,
        "disputed": args.default_disputed,
    }
    if args.default_notes is not None:
        defaults["notes"] = args.default_notes

    created = 0
    updated = 0
    for raw_claim in raw_claims:
        record = normalize_claim(raw_claim, defaults)
        operation = upsert_claim(payload, record)
        if operation == "created":
            created += 1
        else:
            updated += 1

    write_ledger(ledger_path, payload)
    print(
        json.dumps(
            {
                "created": created,
                "updated": updated,
                "claim_count": len(payload["claims"]),
                "ledger_path": str(ledger_path.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
