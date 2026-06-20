---
name: bd-project-evaluation
description: Use when a user wants a BD-style project evaluation package for a drug, device, health product, or other business asset, especially when they ask for intermediate research reports, layered scoring, valuation, deal recommendations, or a final report built from local materials, web research, or both.
---

# BD Project Evaluation

Build a BD-style evaluation package from:

- a local project folder
- a project or product name
- or both together

The package must include intermediate research reports, four-layer scoring, finance and deal outputs, a final report in Markdown and DOCX, and optional PDF export via the separately installed `kami` skill.

Treat `scripts/` and `references/` as paths relative to this skill directory, not relative to the user's project folder.

## When to Use

Use this skill when the user asks for any of the following:

- a BD project evaluation report
- an investment or deal assessment package
- intermediate research reports plus a final board-style report
- valuation, transaction mode, or key terms for a target asset
- local-material-first analysis with automatic web supplementation

Do not use this skill for:

- a single narrow question such as only "what is the market size"
- pure news summarization
- a legal contract review without broader BD evaluation

## Inputs

Accept these modes:

1. Local folder only
2. Project name only
3. Hybrid: local folder plus project name

Default behavior:

- local materials first
- automatically supplement missing facts with web research when tools allow it
- separate sourced facts from inference
- record local and web provenance in `manifest.json`

## Output Layout

Default output root:

```text
bd-output/<project-name>/
```

Required subdirectories:

```text
00_factbook/
10_research/
20_layers/
30_finance_and_deal/
40_final_report/
50_exports/
```

## Workflow

Read these references at the start:

1. `references/workflow.md`
2. `references/artifact-schema.md`
3. `references/report-outline.md`

Then execute in this order:

1. Initialize the run directory with `scripts/init_run.py`
2. Build the factbook and evidence ledger
3. Produce the intermediate research reports
4. Run a research completeness review
5. Synthesize the four layers
6. Reconcile the weighted score with `scripts/reconcile_scores.py`
7. Produce finance, valuation, and deal outputs
8. Run an investment committee consistency review
9. Write the final Markdown report
10. Convert the final Markdown report to DOCX with `scripts/markdown_to_docx.py`
11. If the user requested PDF, read `references/kami-handoff.md` and delegate export to the installed `kami` skill
12. Refresh the artifact index with `scripts/build_manifest.py`

## Execution Rules

- Use exact output filenames from `references/report-outline.md`
- Use the canonical weights from `references/scoring-model.md`
- Use `references/source-priority.md` whenever local and web evidence conflict
- Use `references/web-research-playbook.md` whenever the run needs web supplementation
- Use `references/prompt-contracts.md` when drafting each report
- Use `references/subagent-contract.md` whenever specialist work is delegated
- Use `references/quality-gates.md` before finalizing any stage
- If the platform supports subagents and the user explicitly wants parallel agent work, specialist passes may be delegated in parallel only with disjoint file ownership
- If subagent delegation is unavailable or not requested, execute the same workflow inline and preserve the same artifact boundaries
- Downstream stages may only synthesize approved upstream artifacts; do not introduce fresh factual claims in layers, finance, committee, or final report stages

## Quality Rules

Before moving from one stage to the next, enforce:

- schema completeness
- numeric consistency
- provenance completeness
- evidence ledger completeness for material claims
- no template leakage from unrelated assets or disease areas
- no weight drift from the canonical scoring model
- explicit stage review approval when required by `references/workflow.md`

If a blocking conflict remains unresolved:

- keep the artifact
- mark the conflict explicitly
- carry the conflict forward into the final report instead of silently averaging

## DOCX and PDF

DOCX is generated inside this skill by converting the final Markdown report with:

```text
scripts/markdown_to_docx.py
```

PDF is not generated directly in this skill. When PDF is requested:

1. ensure `40_final_report/final-report.md` exists
2. ensure `40_final_report/final-report.docx` exists
3. read `references/kami-handoff.md`
4. delegate PDF export to the installed `kami` skill
5. update `manifest.json` after export succeeds or fails

If PDF export fails, the overall run still succeeds as long as the Markdown and DOCX reports exist.

## References to Read

- Always:
  - `references/workflow.md`
  - `references/artifact-schema.md`
  - `references/report-outline.md`
- Before delegating specialist work:
  - `references/subagent-contract.md`
- Before scoring:
  - `references/scoring-model.md`
- When using both local and web sources, or when evidence conflicts:
  - `references/source-priority.md`
- When web supplementation is needed:
  - `references/web-research-playbook.md`
- Before writing reports:
  - `references/prompt-contracts.md`
- Before finalizing any stage:
  - `references/quality-gates.md`
- Only when PDF is requested:
  - `references/kami-handoff.md`
