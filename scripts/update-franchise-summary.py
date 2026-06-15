#!/usr/bin/env python3
"""Regenerate franchise-review-summary.csv from outputs/franchises/**/scorecard.md."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs" / "franchises"
REGISTRY = ROOT / "config" / "franchise-fdds.json"
CSV_PATH = ROOT / "outputs" / "franchise-review-summary.csv"
XLSX_PATH = ROOT / "outputs" / "franchise-review-summary.xlsx"

COLUMNS = [
    "review_date", "company", "slug", "recommendation", "total_score",
    "unit_economics", "royalty_value", "system_health", "franchisor_quality",
    "brand_market", "multiunit_scale", "operator_fit",
    "sba_status", "sba_7a_eligible",
    "kill_list_pass", "kill_list_unknown", "kill_list_fail",
    "sector", "entry_path", "asking_price",
    "source_file", "scorecard_path",
]

HEADERS = [
    "Review Date", "Company", "Slug", "Recommendation", "Total Score",
    "Unit Economics", "Royalty Value", "System Health", "Franchisor Quality",
    "Brand & Market", "Multi-Unit Scale", "Operator Fit",
    "SBA Status", "SBA 7(a) Eligible",
    "Kill Pass", "Kill Unknown", "Kill Fail",
    "Sector", "Entry Path", "Asking Price",
    "Source File", "Scorecard Path",
]

DIMENSION_KEYS = {
    "Unit economics": "unit_economics",
    "Royalty value exchange": "royalty_value",
    "System health (Item 20)": "system_health",
    "Franchisor quality": "franchisor_quality",
    "Brand & market": "brand_market",
    "Multi-unit scale path": "multiunit_scale",
    "Operator fit": "operator_fit",
}


def load_registry() -> dict[str, dict]:
    if not REGISTRY.exists():
        return {}
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return {b["slug"]: b for b in data.get("brands", []) if b.get("slug")}


def field(text: str, label: str) -> str:
    match = re.search(rf"\*\*{re.escape(label)}:\*\*\s*(.+)", text)
    return re.sub(r"\*\*", "", match.group(1)).strip() if match else ""


def dimension_score(text: str, label: str) -> str:
    match = re.search(rf"\|\s*{re.escape(label)}\s*\|\s*(\d)\s*\|", text)
    return int(match.group(1)) if match else ""


def parse_scorecard(path: Path, slug: str, registry: dict[str, dict]) -> dict:
    text = path.read_text(encoding="utf-8")
    title = re.match(r"^#\s+(.+?)\s+—\s+Franchise Scorecard", text)
    company = title.group(1).strip() if title else slug

    date_match = re.search(r"\d{4}-\d{2}-\d{2}", field(text, "Date"))
    review_date = date_match.group(0) if date_match else ""

    rec = re.search(r"## Recommendation:\s*\*\*([^*]+)\*\*", text)
    recommendation = rec.group(1).strip() if rec else ""

    total = re.search(r"\|\s*\*\*TOTAL\*\*\s*\|[^|]*\|[^|]*\|\s*\*\*(\d+)/100\*\*", text)
    total_score = int(total.group(1)) if total else ""

    kill = re.search(
        r"\*\*Kill-list summary:\*\*\s*(\d+)\s*Pass\s*[·/]\s*(\d+)\s*Unknown\s*[·/]\s*\*?\*?(\d+)\s*Fail",
        text,
    )

    reg = registry.get(slug, {})
    sba = reg.get("sba") or {}

    row = {k: "" for k in COLUMNS}
    row.update(
        {
            "review_date": review_date,
            "company": company,
            "slug": slug,
            "recommendation": recommendation,
            "total_score": total_score,
            "sector": field(text, "Sector"),
            "entry_path": field(text, "Entry path"),
            "asking_price": field(text, "Asking price / implied multiple"),
            "source_file": reg.get("source_file", ""),
            "scorecard_path": str(path.relative_to(ROOT)),
            "sba_status": sba.get("status", ""),
            "sba_7a_eligible": sba.get("sba_7a_eligible", ""),
        }
    )

    if kill:
        row["kill_list_pass"] = int(kill.group(1))
        row["kill_list_unknown"] = int(kill.group(2))
        row["kill_list_fail"] = int(kill.group(3))

    for label, key in DIMENSION_KEYS.items():
        row[key] = dimension_score(text, label)

    return row


def collect_rows() -> list[dict]:
    registry = load_registry()
    rows = []
    if not OUTPUTS.exists():
        return rows
    for scorecard in sorted(OUTPUTS.glob("*/scorecard.md")):
        slug = scorecard.parent.name
        rows.append(parse_scorecard(scorecard, slug, registry))
    rows.sort(key=lambda r: (r["review_date"], r["company"]), reverse=True)
    return rows


def write_csv(rows: list[dict]) -> None:
    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_xlsx(rows: list[dict]) -> bool:
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        from openpyxl.utils import get_column_letter
    except ImportError:
        return False

    wb = Workbook()
    ws = wb.active
    ws.title = "Franchises"
    ws.append(HEADERS)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row in rows:
        ws.append([row.get(k, "") for k in COLUMNS])
    for idx in range(1, len(HEADERS) + 1):
        ws.column_dimensions[get_column_letter(idx)].width = 16
    ws.column_dimensions["B"].width = 28
    wb.save(XLSX_PATH)
    return True


def main() -> None:
    rows = collect_rows()
    write_csv(rows)
    has_xlsx = write_xlsx(rows)
    print(f"Updated {CSV_PATH.relative_to(ROOT)} ({len(rows)} franchises)")
    if has_xlsx:
        print(f"Updated {XLSX_PATH.relative_to(ROOT)}")
    else:
        print("openpyxl not installed — CSV only")


if __name__ == "__main__":
    main()
