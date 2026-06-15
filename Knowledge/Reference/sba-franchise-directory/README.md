# SBA Franchise Directory (local copy)

**Effective date:** 2026-05-27  
**Source file:** `franchise-directory-2026-05-27.xlsx` (from SBA; downloaded 2026-06-15)  
**Config:** `config/sba-franchise-directory.json` (create from `sba-franchise-directory.example.json` via `./scripts/setup.sh`)

## When to use

Run on **every new franchise FDD** before scoring or franchisor meetings. SBA 7(a) is the default greenfield financing path — if the brand is not 7(a)-eligible, Path C investment math changes materially.

## Check eligibility

```bash
# All brands in franchise-fdds.json
python3 scripts/check-sba-franchise-eligibility.py --all

# Single brand
python3 scripts/check-sba-franchise-eligibility.py --slug example-brand

# Ad hoc name
python3 scripts/check-sba-franchise-eligibility.py --name "Some Brand"
```

**Outputs:**
- `outputs/franchise-sba-eligibility.csv` — summary table
- `config/franchise-fdds.json` — `sba` block per brand (updated on `--all` / `--slug`)
- `franchise-directory-2026-05-27.csv` — searchable cache of full directory

## Status meanings

| Status | SBA 7(a)? | Meaning |
|--------|-----------|---------|
| `eligible_standard` | Yes | Listed with S-code; franchisor certification on file; no addendum |
| `eligible_with_addendum` | Yes | Listed; must execute SBA Form 2462 addendum at closing |
| `eligible_review` | Yes* | Listed with S-code; confirm cert/addendum with lender |
| `not_listed` | No | No match — 7(a) unlikely without SBA franchise review |
| `ineligible` | No | No S-code or FTC status `E` |
| `disaster_assistance_only` | No | Directory note restricts to disaster loans only |

## Updating the directory

1. Download latest xlsx from [SBA Franchise Directory](https://www.sba.gov/document/support-franchise-directory)
2. Save as `Knowledge/Reference/sba-franchise-directory/franchise-directory-YYYY-MM-DD.xlsx`
3. Update `config/sba-franchise-directory.json` → `workspace_file`, `effective_date`
4. Add `brand_aliases` for new slugs if name matching fails
5. Run `python3 scripts/check-sba-franchise-eligibility.py --all`

## Franchise evaluation integration

Per `franchise-evaluation.md` pre-diligence kill list:
- **Pass:** `eligible_standard` or `eligible_with_addendum`
- **Borderline:** `eligible_review` or name match uncertain — confirm with lender
- **Fail (Major):** `not_listed`, `ineligible`, or `disaster_assistance_only`
