# Source Priority

## Default Principle

Use local materials first. Supplement missing or unstable facts with web research automatically when tools allow it.

## Priority Order

Highest to lowest:

1. user-provided structured data
2. user-provided primary source documents
3. official external primary sources
4. peer-reviewed or authoritative literature
5. reputable secondary market databases or research summaries
6. model inference or reconciliation logic

## Conflict Resolution

When local and web evidence conflict:

1. prefer the higher-priority source
2. if priority is similar, prefer the newer source
3. if the conflict remains material, preserve both values and explain the discrepancy

Never silently overwrite a material local number with a web number.

## Missing Data Rule

If a required fact is missing locally:

- search the web when tools allow it
- use official and primary sources first
- follow `web-research-playbook.md`
- if still unavailable, mark the field as unresolved

Do not invent missing regulatory, sales, reimbursement, or valuation facts.

## Provenance Recording

Record in `manifest.json`:

- local files actually used
- external sources actually used

Record in `00_factbook/evidence-ledger.json`:

- material claims reused across stages
- dated web validations
- disputed values carried forward into synthesis

Do not list a source unless it materially informed the package.

## Market and Financial Numbers

For unstable or model-driven numbers such as market size, sales forecasts, and valuation:

- record the source
- record the assumptions
- record whether the number is direct, derived, or reconciled

## Current Information Rule

If the user asks for current status, latest status, this year, today, or another time-sensitive fact:

- treat web validation as mandatory when tools allow it
- make dates explicit in the report
