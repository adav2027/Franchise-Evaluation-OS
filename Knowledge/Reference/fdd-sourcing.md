# Sourcing FDDs (Franchise Disclosure Documents)

Where to find FDD PDFs before you run a review. You need a current FDD on disk at:

```
inbox/franchises/<brand-slug>/fdd.pdf
```

---

## Wisconsin DFI — recommended for samples and practice

Wisconsin publishes registered FDDs online. The portal is one of the easiest state registries to use, and most major franchise brands file here.

**Portal:** [Wisconsin DFI Franchise Search](https://apps.dfi.wi.gov/apps/FranchiseSearch/MainSearch.aspx)

### Step-by-step

1. Open the [Franchise Search](https://apps.dfi.wi.gov/apps/FranchiseSearch/MainSearch.aspx) page.
2. In **Name (Legal or Trade)**, enter the franchisor’s **trade name** (e.g. `Example Brand`) or **legal name** from Item 1 of a prior FDD (e.g. `Example Brand Franchising LLC`).
3. Click **Search**.
4. In the results table, click the franchisor name.
5. On the **Filing Details** page, review the filing list (effective dates, renewal vs. initial).
6. Scroll to the bottom of the page and **download the FDD PDF** for the most recent effective filing.
7. Save locally:

   ```bash
   mkdir -p inbox/franchises/<brand-slug>
   mv ~/Downloads/<downloaded-file>.pdf inbox/franchises/<brand-slug>/fdd.pdf
   ```

8. Register the brand in `config/franchise-fdds.json` (see [SETUP.md](../../SETUP.md) §4).

### Tips

| Issue | What to try |
|-------|-------------|
| No results | Search the **legal entity name** from the franchisor website or SBA Franchise Directory, not only the consumer brand |
| Multiple filings | Use the **latest effective date** unless you are diligencing a specific historical version |
| Large PDF | Normal — full FDDs are often 200–400+ pages |
| Practice / samples | Pick 2–3 brands in sectors from your `config/search-mandate.md` and run the full kill-list workflow |

### Legal / usage notes

- FDDs are disclosure documents for prospective franchisees. Use them for **your own evaluation**, not redistribution.
- **Do not commit** FDD PDFs to a public GitHub repo (they are gitignored in this template).
- Wisconsin registration does not mean the brand is registered in **your** state — confirm registration requirements where you plan to operate.

---

## Other sources

| Source | When to use |
|--------|-------------|
| **Franchisor directly** | Official current FDD; required before signing or paying a franchise fee |
| **Franchise broker / consultant** | May provide FDD after qualification — verify version date |
| **Other state registries** | CA, IN, MN, NY, WA, and others publish filings; Wisconsin is usually fastest for search |
| **Unit resale (Path A)** | Seller + franchisor should provide FDD + unit financials |

---

## After you have the PDF

1. **SBA check** — `python3 scripts/check-sba-franchise-eligibility.py --slug <brand-slug>`
2. **Review** — ask your agent to review the FDD, or run `/review-franchise`
3. **Optional extract** — save searchable text to `outputs/franchises/<brand-slug>/fdd-extract.txt` for long documents

See [franchise-evaluation.md](franchise-evaluation.md) for the full review framework.
