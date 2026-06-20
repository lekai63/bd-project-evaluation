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


def choose_value(args):
    if args.value_json is not None:
        return json.loads(args.value_json)
    return args.value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger_path")
    parser.add_argument("--claim-id")
    parser.add_argument("--topic", choices=TOPICS, required=True)
    parser.add_argument("--claim", required=True)
    value_group = parser.add_mutually_exclusive_group(required=True)
    value_group.add_argument("--value")
    value_group.add_argument("--value-json")
    parser.add_argument("--source-type", choices=SOURCE_TYPES, required=True)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--accessed-at")
    parser.add_argument("--published-at")
    parser.add_argument("--directness", choices=DIRECTNESS, required=True)
    parser.add_argument("--time-sensitive", action="store_true")
    parser.add_argument("--disputed", action="store_true")
    parser.add_argument("--notes", default="")
    args = parser.parse_args()

    ledger_path = Path(args.ledger_path)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)

    payload = load_ledger(ledger_path)
    record = normalize_claim(
        {
            "claim_id": args.claim_id,
            "topic": args.topic,
            "claim": args.claim,
            "value": choose_value(args),
            "source_type": args.source_type,
            "source_ref": args.source_ref,
            "accessed_at": args.accessed_at,
            "published_at": args.published_at,
            "directness": args.directness,
            "time_sensitive": args.time_sensitive,
            "disputed": args.disputed,
            "notes": args.notes,
        },
        {},
    )
    operation = upsert_claim(payload, record)
    write_ledger(ledger_path, payload)
    print(
        json.dumps(
            {
                "operation": operation,
                "claim_id": record["claim_id"],
                "claim_count": len(payload["claims"]),
                "ledger_path": str(ledger_path.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
