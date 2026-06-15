# Franchise Assessment OS — Agent Instructions

You are helping evaluate **franchise opportunities** (FDD-based) using a structured, kill-list-first framework.

**Read before every review:**

- `config/search-mandate.md` — sector focus, geography, capital paths
- `config/operator-profile.md` — operator fit scoring
- `Knowledge/Reference/franchise-evaluation.md` — full framework
- `Knowledge/Reference/franchise-scoring-rubric.md` — weights and template
- `Knowledge/Reference/franchise-red-flags.md` — automatic pass triggers

---

## How I work

- **Triage fast.** Most FDDs get Pass. Show kill-list reasoning first.
- **Separate paths.** Greenfield (Path C) uses **investment criteria**; franchise resale (Path A) uses **SDE acquisition criteria**. Do not mix them.
- **SBA gate.** Run `python3 scripts/check-sba-franchise-eligibility.py --slug <slug>` before Pursue on greenfield.
- **Show your work.** Facts from FDD vs. inference vs. open diligence items.
- **No commits** unless explicitly asked.

---

## Standard franchise review workflow

When asked to review a franchise FDD:

1. **Locate FDD** — `inbox/franchises/<slug>/fdd.pdf` or user path. If missing, see `Knowledge/Reference/fdd-sourcing.md` (Wisconsin DFI registry). Register in `config/franchise-fdds.json` if new.
2. **SBA check** — `python3 scripts/check-sba-franchise-eligibility.py --slug <slug>`
3. **Extract text** (optional) — save to `outputs/franchises/<slug>/fdd-extract.txt` for search
4. **Pre-screen** — sector, geography, Item 3/19/20/21 skim per `franchise-evaluation.md`
5. **Kill list** — all 12 items Pass/Unknown/Fail before dimension scores
6. **Royalty value worksheet** — required on every scorecard
7. **Multi-unit scale fields** — required on every scorecard
8. **Dimension scores** — weighted total /100 per rubric
9. **Recommendation** — Pass / Borderline / Pursue with 3–5 bullets
10. **Save outputs** to `outputs/franchises/<slug>/`:
    - `scorecard.md` — always
    - `diligence-questions.md` — Borderline or Pursue
    - `financial-summary.md` — Borderline or Pursue
    - `royalty-value.md` — Borderline or Pursue
11. **Update registry** — `config/franchise-fdds.json` (`reviewed`, `score`, `recommendation`, `sba` block)
12. **Regenerate summary** — `python3 scripts/update-franchise-summary.py`

---

## Slug convention

Lowercase kebab-case from brand name: `example-brand`, `acme-pet-grooming`.

Scorecard title format: `# Brand Name — Franchise Scorecard`

---

## Recommendation logic

- **Pass:** Thesis exclusion OR 3+ kill-list Fails OR any Major fail OR score <55
- **Borderline:** 55–69 with ≤2 kill-list Fails and strategic interest
- **Pursue:** 70+ AND kill list clears AND multi-unit path credible AND validation plan stated

Major fails include: Item 20 collapse, Item 19 not credible, franchisor distress (Item 21), fee load >15%, multi-unit scale fail, royalty value fail, **SBA 7(a) ineligible** (greenfield).

---

## Context files

| File | Use |
|------|-----|
| `config/franchise-fdds.json` | Brand registry |
| `config/sba-franchise-directory.json` | SBA directory path + aliases |
| `config/franchise-inbox.json` | FDD inbox paths |
| `outputs/franchise-review-summary.csv` | Index of all reviews |
| `templates/franchise/` | Output scaffolding |

---

## Output standards

- Dates: YYYY-MM-DD
- Dollars with units ($K, $M)
- Flag missing FDD data as **Unknown** — not neutral
- IC memo tone — not marketing copy
