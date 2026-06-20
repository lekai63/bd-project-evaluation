# Artifact Schema

## `manifest.json`

```json
{
  "run_id": "uuid",
  "project_name": "string",
  "mode": "local_only|web_only|hybrid",
  "input": {
    "folder": "string|null",
    "query": "string|null"
  },
  "artifacts": {
    "factbook": [],
    "research": [],
    "layers": [],
    "finance_and_deal": [],
    "final_report": [],
    "exports": []
  },
  "decision": {
    "rating": "A|B|C|D|null",
    "score": "0.0|null",
    "recommendation": "proceed|cautiously_proceed|watch|reject|null"
  },
  "provenance": {
    "local_sources_used": [],
    "web_sources_used": []
  },
  "export_status": {
    "docx": "not_started|success|failed",
    "pdf": "not_requested|requested|success|failed"
  },
  "export_errors": {
    "docx": "string|null",
    "pdf": "string|null"
  },
  "updated_at": "ISO-8601 string"
}
```

## `factbook.json`

```json
{
  "project_name": "string",
  "asset_type": "drug|device|health_product|other",
  "owner_or_company": "string",
  "approval_or_registration": {
    "id": "string",
    "status": "string"
  },
  "core_indications_or_use_cases": [],
  "form_factor": "string",
  "pricing": {
    "current": "string",
    "notes": "string"
  },
  "reimbursement": {
    "status": "string",
    "notes": "string"
  },
  "commercial_state": {
    "current_sales": "string",
    "channels": []
  },
  "supply_and_capacity": {
    "raw_material": "string",
    "capacity": "string",
    "constraints": []
  },
  "known_risks": [],
  "data_gaps": [],
  "provenance": {
    "local": [],
    "web": []
  }
}
```

## `evidence-ledger.json`

```json
{
  "claims": [
    {
      "claim_id": "string",
      "topic": "factbook|research|layers|finance_and_deal|final_report",
      "claim": "string",
      "value": "string|number|array|object",
      "source_type": "local_structured|local_primary|official_web|literature|secondary|inference",
      "source_ref": "relative path or URL",
      "accessed_at": "ISO-8601 string",
      "published_at": "ISO-8601 string|null",
      "directness": "direct|derived|reconciled",
      "time_sensitive": false,
      "disputed": false,
      "notes": "string"
    }
  ]
}
```

## `layer-scores.json`

```json
{
  "weights": {
    "strategic": 0.30,
    "policy": 0.25,
    "clinical": 0.25,
    "commercial": 0.20
  },
  "layers": {
    "strategic": {
      "score": 0.0,
      "rating": "A|B|C|D",
      "subscores": []
    },
    "policy": {
      "score": 0.0,
      "rating": "A|B|C|D",
      "subscores": []
    },
    "clinical": {
      "score": 0.0,
      "rating": "A|B|C|D",
      "subscores": []
    },
    "commercial": {
      "score": 0.0,
      "rating": "A|B|C|D",
      "subscores": []
    }
  }
}
```

## `investment-score.json`

```json
{
  "canonical_score": 0.0,
  "rating": "A|B|C|D",
  "recommendation": "proceed|cautiously_proceed|watch|reject",
  "weight_config": {
    "strategic": 0.30,
    "policy": 0.25,
    "clinical": 0.25,
    "commercial": 0.20
  },
  "source_weight_config": {
    "strategic": 0.30,
    "policy": 0.25,
    "clinical": 0.25,
    "commercial": 0.20
  },
  "weight_drift_detected": false,
  "layer_scores": {
    "strategic": 0.0,
    "policy": 0.0,
    "clinical": 0.0,
    "commercial": 0.0
  },
  "top_risks": [],
  "recommended_transaction_mode": "string",
  "valuation_summary": "string"
}
```

## Path Rules

- store paths in `manifest.json` as relative paths from the run directory
- do not include directories that do not exist
- only list final files, not scratch notes
- store `evidence-ledger.json` under `00_factbook/`
