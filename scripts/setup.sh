#!/usr/bin/env bash
# Bootstrap local config from templates (idempotent).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

copy_if_missing() {
  local src="$1" dest="$2"
  if [[ ! -f "$dest" ]]; then
    cp "$src" "$dest"
    echo "Created $dest"
  fi
}

mkdir -p inbox/franchises outputs/franchises Knowledge/Reference/sba-franchise-directory

copy_if_missing config/search-mandate.template.md config/search-mandate.md
copy_if_missing config/operator-profile.template.md config/operator-profile.md
copy_if_missing config/franchise-fdds.example.json config/franchise-fdds.json
copy_if_missing config/franchise-inbox.example.json config/franchise-inbox.json
copy_if_missing config/sba-franchise-directory.example.json config/sba-franchise-directory.json

echo ""
echo "Franchise Assessment OS ready."
echo "Next:"
echo "  1. Edit config/search-mandate.md and config/operator-profile.md"
echo "  2. pip install openpyxl"
echo "  3. Add SBA directory xlsx to Knowledge/Reference/sba-franchise-directory/"
echo "  4. Drop FDDs in inbox/franchises/<slug>/fdd.pdf"
