# Prompt Contracts

## Purpose

Treat each report as if it were produced by a specialist unit with a narrow scope. Even when the workflow runs inline, keep those boundaries.

## Global Contract

Every report must:

1. stay within its scope
2. distinguish facts from inference
3. show assumptions behind important numbers
4. end with BD implications, not just raw research findings
5. cite only approved upstream artifacts for downstream synthesis stages

## Delegated Specialist Contract

When a stage uses subagents, every specialist must follow `subagent-contract.md` and return:

```json
{
  "status": "DONE|DONE_WITH_CONCERNS|NEEDS_CONTEXT|BLOCKED",
  "summary": "string",
  "key_findings": [],
  "critical_claims": [
    {
      "claim_id": "optional string",
      "topic": "optional string",
      "claim": "string",
      "value": "string|number|array|object",
      "source_type": "optional string",
      "source_ref": "optional string",
      "published_at": "optional ISO-8601 string",
      "directness": "optional string",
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

Do not treat free-form prose as a substitute for this payload when the run is delegated.

## Report Contracts

### `market-sizing.md`

Must answer:

- how large is the theoretical market
- how much is realistically reachable
- what assumptions drive the scenarios

Must include:

- target population
- treatment or usage funnel
- scenario table or bullet equivalents
- source notes

### `market-ceiling.md`

Must answer:

- what prevents theoretical TAM from becoming real sales
- how severe each ceiling factor is

Must include:

- top constraints
- estimated impact on peak potential
- suggested break-through paths

### `competition-landscape.md`

Must answer:

- who the main competitors are
- why they are stronger or weaker
- where the target can differentiate

### `competitor-matrix.md`

Must include comparable fields when relevant:

- competitor
- product type
- indication or use case
- price band
- reimbursement status
- market position
- key advantage

### `strategic-fit.md`

Must compare at least three buyer archetypes where relevant:

- category incumbent
- adjacent platform expander
- outsider or transformer

Must separate:

- synergy strength
- integration difficulty

### `policy-access.md`

Must answer:

- reimbursement status
- procurement or pricing pressure
- market access bottlenecks
- relevant policy tailwinds

### `regulatory-label-risk.md`

Must answer:

- what the label or compliance gaps are
- how serious they are
- what remediation path is needed

### `mechanism-and-pharmacology.md`

Must answer:

- what the proposed mechanism is
- how much commercial support it provides

Do not present mechanism data as clinical proof.

### `clinical-evidence.md`

Must answer:

- where the asset sits on the evidence pyramid
- what evidence is missing
- how expensive and slow the evidence upgrade path is

### `guideline-status.md`

Must answer:

- whether the asset appears in guidelines, consensus, pathways, or formularies
- what that absence or presence means for adoption

### `adherence.md`

Must answer:

- how practical the asset is to use
- which factors help or hurt persistence and compliance

### `commercialization-path.md`

Must answer:

- which channels should be attacked first
- which channels should be delayed or avoided
- why the path fits the asset

### `hospital-access.md`

Must compare:

- tertiary institutions
- secondary institutions
- primary or grassroots institutions
- private or flexible channels when relevant

### `supply-chain-and-capacity.md`

Must answer:

- input stability
- capacity sufficiency
- quality stability
- concentration and seasonal risk

### `cost-structure.md`

Must answer:

- major cost buckets
- what drives margin risk
- where cost control is realistic

## Upstream Boundary Rules

- `10_research/` artifacts may use local materials and approved web supplementation
- `20_layers/` artifacts may use only approved `10_research/` artifacts plus the factbook
- `30_finance_and_deal/` artifacts may use only approved `20_layers/` artifacts plus approved upstream research
- `40_final_report/final-report.md` may use only approved upstream artifacts from earlier stages

No downstream artifact may invent a fresh fact that was not established earlier in the run.

## Layer Contracts

Each layer report must include:

- score
- rating
- weighted subscores
- top three blocking risks
- short BD implication

Each layer report must name the upstream research artifacts it relied on.

## Finance and Deal Contracts

### `sales-forecast.md`

Must include:

- optimistic, base, and pessimistic scenarios
- time horizon
- peak sales logic

### `financial-model.md`

Must include:

- revenue path
- gross margin assumption
- promotion or operating cost assumption
- ROI or payback discussion

Must reconcile any material difference between the forecast and layer-level commercial assumptions.

### `valuation.md`

Must include:

- at least two methods
- risk discount logic
- recommended valuation range

### `deal-mode-comparison.md`

Must compare the relevant transaction options and explain why the recommended mode fits the score profile.

### `deal-structure.md`

Must include:

- payment structure
- milestone logic if used
- downside protection

### `key-terms.md`

Must list the must-have terms, the red-line risks, and the negotiable terms.

## Final Report Contract

`final-report.md` must synthesize approved upstream artifacts only. It must not invent fresh analysis at the end.
