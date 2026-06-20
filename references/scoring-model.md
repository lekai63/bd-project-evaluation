# Scoring Model

## Canonical Layer Weights

Use these weights for every run:

```json
{
  "strategic": 0.30,
  "policy": 0.25,
  "clinical": 0.25,
  "commercial": 0.20
}
```

No alternate weighting is allowed unless the user explicitly changes the model.

## Rating Bands

| Score | Rating | Meaning |
|---|---|---|
| 8.0-10.0 | A | strong recommendation |
| 6.5-7.9 | B | conditional recommendation |
| 5.0-6.4 | C | cautious proceed or watch |
| 0.0-4.9 | D | not recommended |

## Layer Definitions

### Layer 1: Strategic

Purpose:

- determine whether the asset matters enough to evaluate commercially

Subscores:

| Subscore | Weight |
|---|---|
| market attractiveness | 0.40 |
| reachable market or market space | 0.35 |
| competitive barrier or defensibility | 0.25 |

### Layer 2: Policy

Purpose:

- determine reimbursement, access, procurement, and regulatory environment quality

Subscores:

| Subscore | Weight |
|---|---|
| reimbursement coverage | 0.25 |
| procurement risk | 0.20 |
| regulatory or label compliance | 0.20 |
| policy support or tailwind | 0.15 |
| access barrier | 0.20 |

### Layer 3: Clinical

Purpose:

- determine whether the asset has enough evidence and usability to support adoption

Subscores:

| Subscore | Weight |
|---|---|
| clinical evidence strength | 0.40 |
| guideline or consensus status | 0.30 |
| adherence or use practicality | 0.30 |

### Layer 4: Commercial

Purpose:

- determine whether the asset can actually be commercialized with acceptable economics

Subscores:

| Subscore | Weight |
|---|---|
| commercialization path clarity | 0.30 |
| investment return profile | 0.35 |
| supply chain and capacity stability | 0.20 |
| execution or team feasibility | 0.15 |

## Decision Vocabulary

Use one of these normalized recommendations:

- `proceed`
- `cautiously_proceed`
- `watch`
- `reject`

Typical mapping:

| Rating | Default recommendation |
|---|---|
| A | proceed |
| B | proceed |
| C | cautiously_proceed or watch |
| D | reject |

Choose `watch` instead of `cautiously_proceed` when uncertainty dominates and there is no immediate transaction path.

## Reconciliation Rule

When intermediate reports contain different layer weights or different total scores:

1. keep the source report unchanged
2. recalculate the canonical weighted score
3. expose the drift in the investment committee summary
4. use the canonical result in `investment-score.json`
