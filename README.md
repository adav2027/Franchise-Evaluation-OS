# Franchise Assessment OS

A **template operating system** for evaluating franchise opportunities (FDD-based) with consistent scorecards, kill lists, SBA eligibility checks, and AI-assisted review workflows.

Built for searchers, operators, and advisors who want discipline before franchise fees — not another spreadsheet.

---

## What this is

| Component | Purpose |
|-----------|---------|
| **Reference framework** | Kill list, scoring rubric, red flags, capital criteria (greenfield vs resale) |
| **Outputs** | One folder per brand: scorecard, financial summary, diligence questions, royalty value |
| **SBA checker** | Match brands against the SBA Franchise Directory |
| **Agent skill** | `/review-franchise` workflow for Claude / Cursor |
| **Summary index** | `franchise-review-summary.csv` regenerated from scorecards |

This repo is **franchise-only**. It does not include CIM / independent SMB acquisition workflows.

---

## Quick start

```bash
git clone <your-repo-url> franchise-assessment-os
cd franchise-assessment-os
./scripts/setup.sh
```

Then:

1. Edit `config/search-mandate.md` and `config/operator-profile.md` (copied from templates)
2. Download sample FDDs from [Wisconsin DFI Franchise Search](https://apps.dfi.wi.gov/apps/FranchiseSearch/MainSearch.aspx) → save as `inbox/franchises/<brand-slug>/fdd.pdf` ([guide](Knowledge/Reference/fdd-sourcing.md))
3. Ask your AI agent: **"Review the franchise FDD for `<brand>`"** or run `/review-franchise`
4. Run `python3 scripts/check-sba-franchise-eligibility.py --slug <brand-slug>`
5. Run `python3 scripts/update-franchise-summary.py`

See [SETUP.md](SETUP.md) for full configuration.

---

## Workspace layout

```
franchise-assessment-os/
├── CLAUDE.md                 # Agent instructions (Cursor / Claude Code)
├── config/                   # Your mandate, brand registry, SBA directory pointer
├── inbox/franchises/         # FDD PDFs (gitignored)
├── Knowledge/Reference/      # Framework docs (edit rarely); includes fdd-sourcing.md
├── outputs/franchises/       # Scorecards & analysis per brand
├── scripts/                  # SBA check, summary export, setup
├── templates/franchise/      # Output templates
└── examples/                 # Sample scorecard structure
```

---

## Core workflow

```mermaid
flowchart LR
  FDD[FDD in inbox] --> SBA[SBA eligibility check]
  SBA --> Review[AI + framework review]
  Review --> Scorecard[scorecard.md]
  Scorecard --> Outputs[financial / diligence / royalty]
  Scorecard --> Summary[franchise-review-summary.csv]
```

**Decision gates (in order):**

1. Thesis / sector pre-screen
2. SBA 7(a) eligibility (greenfield)
3. Pre-diligence kill list (12 items)
4. Weighted scorecard (0–100)
5. Recommendation: Pass / Borderline / Pursue

---

## Customization

| File | Customize? |
|------|------------|
| `config/search-mandate.md` | **Yes** — sectors, geography, SDE targets, capital paths |
| `config/operator-profile.md` | **Yes** — your value-add levers for operator-fit scoring |
| `Knowledge/Reference/franchise-*.md` | Rarely — framework; fork if you change rubric weights |
| `config/franchise-fdds.json` | **Yes** — brand registry |
| SBA directory xlsx | **Update quarterly** from [SBA](https://www.sba.gov/document/support-franchise-directory) |

---

## Requirements

- Python 3.9+
- `openpyxl` (optional, for SBA xlsx + summary xlsx): `pip install openpyxl`
- AI coding agent (Cursor, Claude Code) recommended for FDD review

---

## Publishing as a GitHub template

1. Create a new repo on GitHub (e.g. `franchise-assessment-os`)
2. Push this directory:

   ```bash
   cd franchise-assessment-os
   git init
   git add .
   git commit -m "Initial franchise assessment OS template"
   git remote add origin git@github.com:<org>/franchise-assessment-os.git
   git push -u origin main
   ```

3. In GitHub repo **Settings → General → Template repository**, enable **Template repository**

---

## License

MIT — see [LICENSE](LICENSE).
