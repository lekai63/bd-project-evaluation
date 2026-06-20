# Kami Handoff

## Purpose

This skill does not generate PDF directly. It hands the finished report to the separately installed `kami` skill.

## Preconditions

Before delegating to `kami`, confirm:

- `40_final_report/final-report.md` exists
- `40_final_report/final-report.docx` exists
- `manifest.json` has been refreshed

## Handoff Payload

Pass these facts to `kami`:

- project name
- absolute path to `final-report.md`
- absolute path to `final-report.docx`
- desired PDF output path:
  - `50_exports/final-report.pdf`

## Delegation Rule

The main BD evaluation skill owns:

- content generation
- artifact completeness
- DOCX generation
- manifest maintenance

The `kami` skill owns:

- visual export workflow
- PDF generation

## Failure Rule

If `kami` fails:

- preserve the Markdown and DOCX outputs
- record PDF export failure in `manifest.json`
- do not mark the entire BD evaluation run as failed

## Success Rule

If `kami` succeeds:

- store the PDF at `50_exports/final-report.pdf`
- refresh `manifest.json`
- set PDF export status to `success`
