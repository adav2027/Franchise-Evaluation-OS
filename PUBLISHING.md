# Publishing to GitHub

## 1. Create the remote repository

On GitHub: **New repository** → name e.g. `franchise-assessment-os` → **do not** add README (this repo has one).

## 2. Initial commit (from this directory)

```bash
cd franchise-assessment-os
git add -A
git commit -m "Initial franchise assessment OS template"
git branch -M main
git remote add origin git@github.com:<your-org>/franchise-assessment-os.git
git push -u origin main
```

## 3. Enable template mode

GitHub → **Settings** → **General** → check **Template repository**.

Users can then **Use this template** to create their own copy.

## 4. Optional: separate from CC4PMs workspace

This folder lives inside `cc4pms-mastery-v1.0.1` for now. To publish independently:

- Push only `franchise-assessment-os/` as repo root (current layout is already standalone)
- Or `git subtree split` if you later want to extract history

## 5. What stays private (per user fork)

- `config/search-mandate.md` (gitignored — from template)
- `config/operator-profile.md` (gitignored)
- `config/franchise-fdds.json` (gitignored)
- FDD PDFs in `inbox/franchises/`
- SBA directory xlsx (large; users download fresh)

## 6. Migrating existing reviews (optional)

If you forked from another workspace with completed scorecards:

```bash
cp -r /path/to/prior/outputs/franchises/<brand-slug> outputs/franchises/
# Fill config/search-mandate.md and config/operator-profile.md from templates — do not copy personal criteria into the public template
# Download fresh SBA directory xlsx; update config/sba-franchise-directory.json
```

Do **not** push proprietary FDD PDFs to a public template repo.
