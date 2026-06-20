# Workflow

## Purpose

This file defines the execution order for generating a BD evaluation package with stable artifact boundaries.

## Input Modes

### Local folder only

- Use user-provided files as the primary evidence base.
- Do not browse unless the user asked for current validation or a required fact is missing.

### Project name only

- Build the package from web research and any facts the user already supplied.
- Prefer official and primary sources whenever possible.

### Hybrid

- Read local materials first.
- Detect evidence gaps.
- Automatically supplement with web research.
- Track local and web provenance separately in `manifest.json`.

## Stage 0: Initialize the Run

Run:

```bash
python3 <skill-root>/scripts/init_run.py \
  --project-name "<project-name>" \
  --output-root bd-output \
  --folder "<optional-local-folder>" \
  --query "<optional-project-query>"
```

`<skill-root>` means the directory that contains this skill's `SKILL.md`.

This creates:

- the run directory
- all required subdirectories
- an initial `manifest.json`

## Stage 1: Factbook

Write:

- `00_factbook/project-brief.md`
- `00_factbook/factbook.json`
- `00_factbook/evidence-ledger.json`

The factbook must normalize:

- project name
- asset type
- company or rights holder
- approval or registration facts when relevant
- indications or use cases
- dosage or form factor when relevant
- reimbursement status
- current sales or commercialization state
- raw material, capacity, channel, and known risk facts
- unresolved data gaps

After the factbook is written, refresh the manifest.

The factbook stage is also responsible for initializing the evidence ledger for all material claims that downstream stages will reuse.

Add or update ledger entries with:

```bash
python3 <skill-root>/scripts/update_evidence_ledger.py \
  "<run-dir>/00_factbook/evidence-ledger.json" \
  --topic factbook \
  --claim "<normalized claim text>" \
  --value "<value>" \
  --source-type local_primary \
  --source-ref "00_factbook/factbook.json" \
  --directness direct
```

## Stage 2: Intermediate Research Reports

Write these files under `10_research/`:

- `market-sizing.md`
- `market-ceiling.md`
- `competition-landscape.md`
- `competitor-matrix.md`
- `strategic-fit.md`
- `policy-access.md`
- `regulatory-label-risk.md`
- `mechanism-and-pharmacology.md`
- `clinical-evidence.md`
- `guideline-status.md`
- `adherence.md`
- `commercialization-path.md`
- `hospital-access.md`
- `supply-chain-and-capacity.md`
- `cost-structure.md`

If platform tools and user instructions allow parallel specialist work, these reports may be produced in parallel only with the ownership boundaries from `subagent-contract.md`. If not, produce them sequentially with the same filenames.

Every delegated specialist must return the structured payload defined in `subagent-contract.md`.

When a specialist establishes a reusable material claim, append or update the ledger with `update_evidence_ledger.py` before the artifact is treated as approved shared evidence.

When a specialist returns multiple `critical_claims`, batch import them with:

```bash
python3 <skill-root>/scripts/import_evidence_claims.py \
  "<run-dir>/00_factbook/evidence-ledger.json" \
  "<claims-json-path>" \
  --default-topic research \
  --default-source-type secondary \
  --default-source-ref "10_research/<artifact>.md" \
  --default-directness derived
```

Refresh the manifest after this stage.

## Stage 2.5: Research Completeness Review

Before layer synthesis starts, run a research completeness review:

- confirm all mandatory research artifacts exist
- identify unresolved evidence gaps
- identify material numeric conflicts
- decide whether the research quorum is sufficient for scoring

Do not start layer synthesis if a missing research artifact would materially change a layer score.

## Stage 3: Four-Layer Synthesis

Write these files under `20_layers/`:

- `layer-1-strategic.md`
- `layer-2-policy.md`
- `layer-3-clinical.md`
- `layer-4-commercial.md`
- `layer-scores.json`

Use the canonical scoring model from `scoring-model.md`.

Each layer report may synthesize only approved upstream artifacts from `10_research/`. Do not introduce new factual claims in a layer report.

After writing the layer reports, run:

```bash
python3 <skill-root>/scripts/reconcile_scores.py \
  --layer-scores "<run-dir>/20_layers/layer-scores.json" \
  --output "<run-dir>/30_finance_and_deal/investment-score.json"
```

## Stage 4: Finance and Deal

Write these files under `30_finance_and_deal/`:

- `sales-forecast.md`
- `financial-model.md`
- `valuation.md`
- `deal-mode-comparison.md`
- `deal-structure.md`
- `key-terms.md`
- `investment-committee-summary.md`
- `investment-score.json`

Refresh the manifest after this stage.

## Stage 4.5: Investment Committee Consistency Review

Before final report writing starts, run an investment committee consistency review:

- score and recommendation are aligned
- valuation range and transaction mode are aligned
- committee summary names the top blocking risks
- material conflicts are preserved instead of smoothed away

Do not start final report writing if score, valuation, and recommendation are materially inconsistent.

## Stage 5: Final Report

Write these files under `40_final_report/`:

- `final-report.md`
- `final-report.docx`

`final-report.md` may synthesize only approved upstream artifacts from:

- `00_factbook/`
- `10_research/`
- `20_layers/`
- `30_finance_and_deal/`

Do not introduce fresh factual claims in the final report.

Create the DOCX by running:

```bash
python3 <skill-root>/scripts/markdown_to_docx.py \
  "<run-dir>/40_final_report/final-report.md" \
  "<run-dir>/40_final_report/final-report.docx"
```

## Stage 6: Optional PDF Export

Only if the user requested PDF:

1. read `kami-handoff.md`
2. delegate PDF export to the installed `kami` skill
3. write the PDF to:

```text
50_exports/final-report.pdf
```

4. refresh the manifest

PDF export failure does not invalidate the overall report package if Markdown and DOCX exist.

## Stage 7: Final Manifest Refresh

Run:

```bash
python3 <skill-root>/scripts/build_manifest.py \
  "<run-dir>" \
  --manifest "<run-dir>/manifest.json"
```

Pass rating, score, recommendation, and provenance flags when they are known.

## Completion Criteria

The workflow is complete only if:

- all mandatory files exist
- `manifest.json` lists them
- `00_factbook/evidence-ledger.json` exists and contains reusable material claims
- canonical scoring has been reconciled
- required stage reviews have passed or their unresolved issues are explicitly carried forward
- final Markdown and DOCX exist
- PDF status is explicitly recorded when PDF was requested
