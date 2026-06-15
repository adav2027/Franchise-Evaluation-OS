# Example Franchise — Scorecard Structure

This folder shows the **output shape** for a completed review. Replace with your own brand analysis.

See `templates/franchise/scorecard.md` for the blank template.

**Get a sample FDD:** [Wisconsin DFI Franchise Search](https://apps.dfi.wi.gov/apps/FranchiseSearch/MainSearch.aspx) — step-by-step in [fdd-sourcing.md](../../Knowledge/Reference/fdd-sourcing.md).

## Typical deliverables

```
outputs/franchises/<slug>/
  scorecard.md           # always
  financial-summary.md   # borderline+
  diligence-questions.md # borderline+
  royalty-value.md       # borderline+
  fdd-extract.txt        # optional text extract
```

## Workflow commands

```bash
python3 scripts/check-sba-franchise-eligibility.py --slug <slug>
python3 scripts/update-franchise-summary.py
```

Do not commit real FDD PDFs or proprietary franchisor materials to a public template repo.
