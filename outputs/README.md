# Outputs

Franchise reviews — one folder per brand.

```
outputs/franchises/<slug>/
  scorecard.md
  financial-summary.md      # borderline+
  diligence-questions.md    # borderline+
  royalty-value.md          # borderline+
  fdd-extract.txt           # optional
```

**Index:** `franchise-review-summary.csv` (regenerate with `python3 scripts/update-franchise-summary.py`)

Scorecards stay here even for passes — builds a searchable archive.
