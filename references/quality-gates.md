# Quality Gates

## Purpose

These gates prevent the most common failure modes in BD report generation:

- score-weight drift
- numeric drift across reports
- hidden local-vs-web conflicts
- template leakage from unrelated projects
- incomplete artifact indexing
- missing specialist handoff context

## Gate 1: File Completeness

Before leaving a stage:

- every required file for that stage exists
- filenames match `report-outline.md`
- the manifest has been refreshed

If a required file is missing, do not claim stage completion.

## Gate 2: Provenance Completeness

For every report containing factual claims:

- mark whether the claim came from local material, web research, or inference
- when a figure is estimated, list the assumptions directly nearby

If provenance is missing for a critical figure, mark the figure as provisional.

## Gate 2.5: Evidence Ledger Completeness

For material claims reused across stages:

- the claim exists in `00_factbook/evidence-ledger.json`
- the source path or URL is recorded
- time-sensitive claims include explicit dates
- disputed values are marked as disputed

If a material reusable claim is not in the ledger, do not treat it as stable shared evidence.

## Gate 3: Numeric Consistency

Compare repeated metrics across artifacts:

- market size
- current sales
- peak sales
- ROI
- valuation
- layer totals

If repeated values differ materially:

- prefer the higher-priority source from `source-priority.md`
- otherwise show the range
- document the reason in the committee summary

Treat differences above 20% as material unless the reports explicitly use different scenario definitions.

## Gate 4: Canonical Score Reconciliation

Never trust an intermediate total score if the weights are unclear.

Required rule:

1. compute layer scores
2. run `reconcile_scores.py`
3. use the reconciled score in the final committee output

If any document contains a different overall score, keep the document but explicitly call out the drift.

## Gate 4.5: Stage Review Approval

Before entering `20_layers/`, confirm the research completeness review passed.

Before entering `40_final_report/`, confirm the investment committee consistency review passed.

If a stage review fails:

- record the issue
- fix or explicitly carry the issue forward
- do not silently continue as if approved

## Gate 5: Template Leakage

Check for:

- references to the wrong disease area
- references to the wrong product class
- references to the wrong channel strategy
- leftover placeholders or copied company names

If leakage is found:

- fix the contaminated artifact
- rerun the final synthesis for any downstream file that quoted it

## Gate 6: Final Report Sufficiency

Do not finalize `final-report.md` unless it includes:

- executive summary
- four-layer conclusions
- finance and valuation summary
- transaction mode recommendation
- top blocking risks
- next-step recommendation

## Gate 7: Export Gating

Before DOCX export:

- `final-report.md` exists
- headings are clean and consistent
- the report avoids unnecessarily complex markdown tables when a bullet list would suffice

Before PDF delegation:

- `final-report.docx` exists
- `manifest.json` is current
- `kami-handoff.md` has been read

If PDF export fails:

- set `pdf` status to `failed`
- keep the run successful if Markdown and DOCX succeeded
