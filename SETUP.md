# Setup Guide

## 1. Clone and install

```bash
./scripts/setup.sh
pip install openpyxl   # optional; needed for SBA xlsx + summary workbook
```

`setup.sh` copies example configs to active config files (if missing) and creates inbox/output folders.

---

## 2. Configure your mandate

Edit **`config/search-mandate.md`** (from `search-mandate.template.md`):

- Replace all `{{PLACEHOLDER}}` fields — sectors, geography, capital paths, scoring thresholds
- **Portfolio profit target** and multi-unit mandate
- **Path A** (franchise resale) and **Path C** (greenfield) capital criteria

Edit **`config/operator-profile.md`** (from `operator-profile.template.md`):

- Background and value-add levers (Operator fit dimension)
- What you are *not* willing to do day-to-day

---

## 3. FDD inbox

### Where to get FDDs

**Sample and practice FDDs:** use the [Wisconsin DFI Franchise Search](https://apps.dfi.wi.gov/apps/FranchiseSearch/MainSearch.aspx) — search by legal or trade name, open the filing, download the PDF from the bottom of the Filing Details page. Full walkthrough: [Knowledge/Reference/fdd-sourcing.md](Knowledge/Reference/fdd-sourcing.md).

**Official current FDD:** request from the franchisor before any fee or agreement.

### Where to put them

**Option A — Local folder (default)**

```
inbox/franchises/<brand-slug>/fdd.pdf
```

**Option B — Google Drive / shared folder**

Edit `config/franchise-inbox.json`:

```json
{
  "franchise_inbox_path": "/path/to/your/Franchising",
  "franchise_workspace_path": "inbox/franchises"
}
```

Symlink or copy PDFs into `inbox/franchises/<slug>/`.

---

## 4. Register brands

Edit `config/franchise-fdds.json` — add each brand:

```json
{
  "slug": "example-brand",
  "name": "Example Brand",
  "sector": "{{YOUR_SECTOR_LABEL}}",
  "workspace_fdd": "inbox/franchises/example-brand/fdd.pdf",
  "reviewed": false
}
```

---

## 5. SBA Franchise Directory

1. Download the latest xlsx from [SBA Franchise Directory](https://www.sba.gov/document/support-franchise-directory)
2. Save as `Knowledge/Reference/sba-franchise-directory/franchise-directory-YYYY-MM-DD.xlsx`
3. Update `config/sba-franchise-directory.json` → `workspace_file`, `effective_date`
4. Add name aliases under `brand_aliases` if matching fails
5. Run:

   ```bash
   python3 scripts/check-sba-franchise-eligibility.py --all
   ```

---

## 6. Review a franchise

With Claude / Cursor and `CLAUDE.md` loaded:

```
Review the FDD for <brand-slug>
```

Or use the **`/review-franchise`** skill if installed.

**Outputs** land in `outputs/franchises/<brand-slug>/`:

| File | When |
|------|------|
| `scorecard.md` | Always |
| `diligence-questions.md` | Borderline or Pursue |
| `financial-summary.md` | Borderline or Pursue |
| `royalty-value.md` | Borderline or Pursue |
| `fdd-extract.txt` | Optional (text extract for search) |

Then:

```bash
python3 scripts/update-franchise-summary.py
```

---

## 7. Cursor / Claude Code

Point your agent at this repo root. `CLAUDE.md` defines the review workflow.

Optional: copy `.claude/skills/review-franchise/` to your global skills folder or reference it from project settings.

---

## 8. Updating the framework

Fork-friendly areas:

- **Safe to customize:** `config/*`, `templates/franchise/*`
- **Framework (fork to change):** `Knowledge/Reference/franchise-*.md`
- **Do not commit:** FDD PDFs, SBA xlsx (large), secrets
