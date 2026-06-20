# Subagent Contract

## Purpose

Use this contract whenever specialist work is delegated to subagents. The goal is to keep ownership narrow, outputs typed, and downstream synthesis deterministic.

## Ownership Rule

One subagent owns one problem domain and one output file group.

Allowed parallel ownership during `10_research/`:

- market sizing subagent:
  - `market-sizing.md`
  - `market-ceiling.md`
- competition and strategic fit subagent:
  - `competition-landscape.md`
  - `competitor-matrix.md`
  - `strategic-fit.md`
- policy and regulatory subagent:
  - `policy-access.md`
  - `regulatory-label-risk.md`
- clinical evidence subagent:
  - `mechanism-and-pharmacology.md`
  - `clinical-evidence.md`
  - `guideline-status.md`
  - `adherence.md`
- commercialization subagent:
  - `commercialization-path.md`
  - `hospital-access.md`
  - `supply-chain-and-capacity.md`
  - `cost-structure.md`

Do not let two subagents write the same artifact.

## Required Return Payload

Every delegated subagent must return a structured summary:

```json
{
  "status": "DONE|DONE_WITH_CONCERNS|NEEDS_CONTEXT|BLOCKED",
  "summary": "string",
  "key_findings": [],
  "critical_claims": [
    {
      "claim_id": "optional string",
      "topic": "optional if provided by batch import defaults",
      "claim": "string",
      "value": "string|number|array|object",
      "source_type": "optional if provided by batch import defaults",
      "source_ref": "optional if provided by batch import defaults",
      "published_at": "optional ISO-8601 string",
      "directness": "optional if provided by batch import defaults",
      "time_sensitive": false,
      "disputed": false,
      "notes": "string"
    }
  ],
  "sources_used": [],
  "open_questions": [],
  "artifacts_written": []
}
```

## Status Handling

- `DONE`: artifact is complete enough for stage review
- `DONE_WITH_CONCERNS`: artifact exists, but unresolved caveats must be carried into review
- `NEEDS_CONTEXT`: orchestrator must provide missing local files, target definitions, or scope choices before retry
- `BLOCKED`: agent cannot proceed due to unavailable evidence, tool limits, or unresolved contradiction

Never treat `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, or `BLOCKED` as silent success.

## Evidence Rule

Each subagent must:

- separate facts from inference
- record important source paths or URLs
- flag time-sensitive claims
- append material claims to the evidence ledger when the run manages one centrally

When a subagent returns multiple reusable claims, prefer a batch JSON handoff that can be ingested with `import_evidence_claims.py`.

## Review Handoff

Before a downstream stage uses a delegated artifact, the orchestrator must confirm:

1. the artifact file exists
2. the subagent returned a valid payload
3. any `DONE_WITH_CONCERNS` caveats are visible in the next-stage prompt
4. the artifact passed the relevant gate from `quality-gates.md`
