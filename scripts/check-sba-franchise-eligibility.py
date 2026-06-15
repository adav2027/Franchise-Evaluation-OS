#!/usr/bin/env python3
"""Check franchise brands against the SBA Franchise Directory."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
from typing import Iterable, Optional

try:
    import openpyxl
except ImportError:
    print("openpyxl required: pip install openpyxl", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "sba-franchise-directory.json"
FRANCHISE_FDDS_PATH = ROOT / "config" / "franchise-fdds.json"


@dataclass
class DirectoryEntry:
    sba_code: Optional[str]
    brand: str
    ftc_franchise: Optional[str]
    cert_received: Optional[str]
    addendum_needed: Optional[str]
    form_2462: Optional[str]
    negotiated_addendum: Optional[str]
    start_date: Optional[str]
    notes: Optional[str]
    reference_number: Optional[str]


@dataclass
class EligibilityResult:
    slug: str
    brand_name: str
    matched_brand: Optional[str]
    sba_code: Optional[str]
    status: str
    sba_7a_eligible: bool
    addendum_required: bool
    cert_received: bool
    notes: Optional[str]
    directory_effective_date: str
    checked_at: str


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def load_directory(xlsx_path: Path) -> list[DirectoryEntry]:
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    ws = wb["Franchise Directory"]
    entries: list[DirectoryEntry] = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row or not row[1]:
            continue
        entries.append(
            DirectoryEntry(
                sba_code=str(row[0]).strip() if row[0] else None,
                brand=str(row[1]).strip(),
                ftc_franchise=str(row[2]).strip() if row[2] else None,
                cert_received=str(row[3]).strip() if row[3] else None,
                addendum_needed=str(row[4]).strip() if row[4] else None,
                form_2462=str(row[5]).strip() if row[5] else None,
                negotiated_addendum=str(row[6]).strip() if row[6] else None,
                start_date=str(row[7]).strip() if row[7] else None,
                notes=str(row[8]).strip() if row[8] else None,
                reference_number=str(row[9]).strip() if len(row) > 9 and row[9] else None,
            )
        )
    wb.close()
    return entries


def write_csv_cache(entries: list[DirectoryEntry], csv_path: Path) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "sba_code",
                "brand",
                "ftc_franchise",
                "cert_received",
                "addendum_needed",
                "form_2462",
                "negotiated_addendum",
                "start_date",
                "notes",
                "reference_number",
            ],
        )
        writer.writeheader()
        for e in entries:
            writer.writerow(asdict(e))


def score_match(query: str, entry: DirectoryEntry) -> int:
    nq = norm(query)
    nb = norm(entry.brand)
    if not nq or not nb:
        return 0
    if nq == nb:
        return 100
    if nq in nb or nb in nq:
        return 90
    qt, bt = set(nq.split()), set(nb.split())
    overlap = len(qt & bt)
    if overlap >= 2:
        return 70 + overlap
    if overlap == 1 and len(qt) == 1:
        return 40
    return 0


def find_best_match(queries: Iterable[str], entries: list[DirectoryEntry]) -> Optional[DirectoryEntry]:
    best: Optional[DirectoryEntry] = None
    best_score = 0
    for query in queries:
        if not query:
            continue
        for entry in entries:
            s = score_match(query, entry)
            if s > best_score:
                best_score = s
                best = entry
    return best if best_score >= 70 else None


def classify(entry: Optional[DirectoryEntry]) -> tuple[str, bool, bool, bool]:
    if entry is None:
        return "not_listed", False, False, False

    notes = (entry.notes or "").lower()
    code = entry.sba_code or ""
    has_s_code = bool(re.match(r"^S\d+", code, re.I))

    if "only eligible for sba disaster" in notes:
        return "disaster_assistance_only", False, True, False

    if not has_s_code or (entry.ftc_franchise or "").upper() == "E":
        return "ineligible", False, False, False

    addendum_required = (entry.addendum_needed or "").upper() == "Y"
    cert_received = (entry.cert_received or "").upper() == "Y"

    if cert_received and not addendum_required:
        return "eligible_standard", True, False, True

    if addendum_required:
        return "eligible_with_addendum", True, True, cert_received

    if has_s_code and (entry.ftc_franchise or "").upper() == "Y":
        return "eligible_review", True, False, cert_received

    return "ineligible", False, False, cert_received


def check_brand(
    slug: str,
    brand_name: str,
    aliases: list[str],
    entries: list[DirectoryEntry],
    effective_date: str,
) -> EligibilityResult:
    queries = [brand_name, *aliases]
    match = find_best_match(queries, entries)
    status, sba_7a, addendum_required, cert_received = classify(match)
    return EligibilityResult(
        slug=slug,
        brand_name=brand_name,
        matched_brand=match.brand if match else None,
        sba_code=match.sba_code if match else None,
        status=status,
        sba_7a_eligible=sba_7a,
        addendum_required=addendum_required,
        cert_received=cert_received,
        notes=match.notes if match else None,
        directory_effective_date=effective_date,
        checked_at=date.today().isoformat(),
    )


def update_franchise_fdds(results: list[EligibilityResult]) -> None:
    if not FRANCHISE_FDDS_PATH.exists():
        return
    data = load_json(FRANCHISE_FDDS_PATH)
    by_slug = {r.slug: r for r in results}
    for brand in data.get("brands", []):
        r = by_slug.get(brand.get("slug"))
        if not r:
            continue
        brand["sba"] = {
            "checked_at": r.checked_at,
            "directory_effective_date": r.directory_effective_date,
            "sba_code": r.sba_code,
            "matched_brand": r.matched_brand,
            "status": r.status,
            "sba_7a_eligible": r.sba_7a_eligible,
            "addendum_required": r.addendum_required,
            "cert_received": r.cert_received,
            "notes": r.notes,
        }
    data["sba_directory"] = {
        "effective_date": results[0].directory_effective_date if results else None,
        "workspace_file": str(load_json(CONFIG_PATH)["workspace_file"]),
        "last_checked": date.today().isoformat(),
    }
    with FRANCHISE_FDDS_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def write_eligibility_csv(results: list[EligibilityResult], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(results[0]).keys()) if results else [])
        if results:
            writer.writeheader()
            for r in results:
                writer.writerow(asdict(r))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="Check all brands in franchise-fdds.json")
    parser.add_argument("--slug", action="append", help="Check specific slug(s)")
    parser.add_argument("--name", help="Check a one-off brand name")
    parser.add_argument("--no-update-config", action="store_true")
    args = parser.parse_args()

    cfg = load_json(CONFIG_PATH)
    xlsx_path = ROOT / cfg["workspace_file"]
    if not xlsx_path.exists():
        print(f"Directory not found: {xlsx_path}", file=sys.stderr)
        return 1

    entries = load_directory(xlsx_path)
    csv_cache = ROOT / cfg.get("csv_cache", "")
    if csv_cache:
        write_csv_cache(entries, csv_cache)

    effective_date = cfg.get("effective_date", "")
    aliases_map = cfg.get("brand_aliases", {})
    results: list[EligibilityResult] = []

    if args.name:
        results.append(
            check_brand("custom", args.name, [args.name], entries, effective_date)
        )
    else:
        fdd = load_json(FRANCHISE_FDDS_PATH)
        brands = fdd.get("brands", [])
        if args.slug:
            brands = [b for b in brands if b.get("slug") in args.slug]
        elif not args.all:
            parser.error("Specify --all, --slug, or --name")
        for brand in brands:
            slug = brand.get("slug", "")
            name = brand.get("name", slug)
            aliases = aliases_map.get(slug, [])
            results.append(check_brand(slug, name, aliases, entries, effective_date))

    out_path = ROOT / cfg.get("eligibility_output", "outputs/franchise-sba-eligibility.csv")
    write_eligibility_csv(results, out_path)

    if not args.no_update_config and not args.name:
        update_franchise_fdds(results)

    for r in results:
        flag = "PASS" if r.sba_7a_eligible else "FAIL"
        print(
            f"{flag:4}  {r.slug:20}  {r.status:24}  "
            f"code={r.sba_code or '—':6}  match={r.matched_brand or '—'}"
        )
        if r.notes:
            print(f"      notes: {r.notes[:120]}")

    print(f"\nWrote {out_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
