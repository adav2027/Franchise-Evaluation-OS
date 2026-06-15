---
name: review-franchise
description: >-
  Review a franchise FDD and produce scorecard, kill list, SBA check, and diligence outputs.
  Use when the user says /review-franchise or asks to review a franchise FDD.
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
---

## Workflow

1. Read `CLAUDE.md` and `config/search-mandate.md`, `config/operator-profile.md`
2. Read `Knowledge/Reference/franchise-evaluation.md`, `franchise-scoring-rubric.md`, `franchise-red-flags.md`
3. Locate FDD: `inbox/franchises/<slug>/fdd.pdf` or user path. See `Knowledge/Reference/fdd-sourcing.md` for Wisconsin DFI downloads.
4. Run `python3 scripts/check-sba-franchise-eligibility.py --slug <slug>` (or `--name` if new)
5. Produce:
   - Pre-diligence kill list (12 items)
   - Royalty value worksheet
   - Multi-unit scale fields
   - Weighted scorecard (/100)
   - Pass / Borderline / Pursue recommendation
   - `diligence-questions.md`, `financial-summary.md`, `royalty-value.md` if Borderline+
6. Save to `outputs/franchises/<slug>/`
7. Update `config/franchise-fdds.json`
8. Run `python3 scripts/update-franchise-summary.py`

## Slug convention

Lowercase kebab-case: `example-brand`.

Scorecard header: `# Brand Name — Franchise Scorecard`

## Do not

- Apply acquisition/CIM capex rules to greenfield — use Path C investment criteria
- Create git commits unless asked
- Mark Unknown data as Pass
