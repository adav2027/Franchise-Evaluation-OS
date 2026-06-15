# Config

Active config files are **gitignored** — each user creates their own from templates.

## Setup flow

1. Run `./scripts/setup.sh` from repo root.
2. Edit generated files (replace every `{{PLACEHOLDER}}`):
   - `search-mandate.md` ← `search-mandate.template.md`
   - `operator-profile.md` ← `operator-profile.template.md`
3. Copy JSON examples and customize:
   - `franchise-fdds.json` ← `franchise-fdds.example.json`
   - `franchise-inbox.json` ← `franchise-inbox.example.json`
   - `sba-franchise-directory.json` ← `sba-franchise-directory.example.json`

## Where criteria live

| File | Your criteria |
|------|----------------|
| `config/search-mandate.md` | Sectors, geography, profit targets, Path A/C thresholds, scoring bands |
| `config/operator-profile.md` | Operator levers, background fit, hard nos |

| File | Shared framework |
|------|------------------|
| `Knowledge/Reference/franchise-evaluation.md` | Kill list, FDD checklist, diligence sequence |
| `Knowledge/Reference/franchise-scoring-rubric.md` | Weights and scorecard template |
| `Knowledge/Reference/franchise-red-flags.md` | Automatic pass triggers |
| `templates/franchise/scorecard.md` | Output scaffolding |

Framework docs **reference** your config files — they do not embed your numbers.
