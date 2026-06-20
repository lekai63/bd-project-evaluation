#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


DEFAULT_WEIGHTS = {
    "strategic": 0.30,
    "policy": 0.25,
    "clinical": 0.25,
    "commercial": 0.20,
}

LAYER_ORDER = ("strategic", "policy", "clinical", "commercial")


def rating_for(score: float) -> str:
    if score >= 8.0:
        return "A"
    if score >= 6.5:
        return "B"
    if score >= 5.0:
        return "C"
    return "D"


def recommendation_for(rating: str) -> str:
    return {
        "A": "proceed",
        "B": "proceed",
        "C": "cautiously_proceed",
        "D": "reject",
    }[rating]


def canonical_weights() -> dict:
    return dict(DEFAULT_WEIGHTS)


def normalize_source_weights(raw_weights):
    source_weights = {}
    for name in LAYER_ORDER:
        if isinstance(raw_weights, dict) and name in raw_weights:
            source_weights[name] = float(raw_weights[name])
        else:
            source_weights[name] = DEFAULT_WEIGHTS[name]
    return source_weights


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--layer-scores", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--transaction-mode", default="")
    parser.add_argument("--valuation-summary", default="")
    parser.add_argument("--top-risk", action="append", default=[])
    args = parser.parse_args()

    layer_scores = json.loads(Path(args.layer_scores).read_text(encoding="utf-8"))
    layers = layer_scores["layers"]
    weights = canonical_weights()
    source_weights = normalize_source_weights(layer_scores.get("weights"))
    canonical_score = round(
        sum(float(layers[name]["score"]) * float(weights[name]) for name in LAYER_ORDER),
        2,
    )
    rating = rating_for(canonical_score)
    payload = {
        "canonical_score": canonical_score,
        "rating": rating,
        "recommendation": recommendation_for(rating),
        "weight_config": weights,
        "source_weight_config": source_weights,
        "weight_drift_detected": source_weights != weights,
        "layer_scores": {name: float(layers[name]["score"]) for name in LAYER_ORDER},
        "top_risks": args.top_risk,
        "recommended_transaction_mode": args.transaction_mode,
        "valuation_summary": args.valuation_summary,
    }
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(str(output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
