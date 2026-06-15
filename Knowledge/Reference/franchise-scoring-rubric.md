# Franchise Scoring Rubric

Score each dimension 1–5. Multiply by weight. Total = weighted average × 20 (scale of 0–100).

**Use with:** `franchise-evaluation.md` kill list and `config/operator-profile.md`.

---

## Dimensions

| Dimension | Weight | 1 (Poor) | 3 (Acceptable) | 5 (Strong) |
|-----------|--------|----------|----------------|------------|
| **Unit economics** | 22% | SDE below threshold; declining; fee load unsustainable | Meets SDE range; stable margins after fees | Above threshold; expanding unit margins; clean P&Ls |
| **Royalty value exchange** | 15% | Fees exceed demonstrable value; vendors above market; ad fund opaque | Net value ~breakeven; some CAC or OpEx savings | Quantified value ≥ fees; strong brand CAC + vendor/tech savings |
| **System health (Item 20)** | 17% | Net closures; accelerating failures | Stable base; modest growth | Net openings; low closure rate; healthy transfers |
| **Franchisor quality** | 10% | Item 21 distress; litigation pattern; weak support | Solvent franchisor; adequate support | Strong balance sheet; franchisees praise support |
| **Brand & market** | 10% | Declining category; stale brand | Stable category; regional strength | Growing category; differentiated brand; tailwind in target geography |
| **Multi-unit scale path** | 14% | Fails multi-unit mandate in `config/search-mandate.md` | Borderline: thin multi-unit proof | Meets mandate: proven multi-unit path to portfolio profit target |
| **Operator fit** | 12% | Compliance-only role; craft dependency | Some local levers within guidelines | Clear operator levers per `config/operator-profile.md` |

---

## Pre-Diligence Kill List (Required on Every Scorecard)

Score each item **Pass / Unknown / Fail** per `franchise-evaluation.md`. Include before dimension scores.

| Kill-list item | Result | Notes |
|----------------|--------|-------|
| Item 20 — system health | | |
| Item 19 — financial representations | | |
| Item 21 — franchisor financials | | |
| Total recurring fees (≤12% gross) | | |
| Unit / portfolio SDE in range | | |
| Transfer approval & fees | | |
| Territory protection | | |
| Lease assignability | | |
| Seller motivation & transition | | |
| Validation calls (3+) | | |
| Multi-unit scale (portfolio profit path) | | |
| Royalty value exchange | | |
| **SBA 7(a) eligibility** | | Run `scripts/check-sba-franchise-eligibility.py` — see `sba-franchise-directory/README.md` |

**Kill-list summary:** X Pass / X Unknown / X Fail — any Major fail?

## Royalty Value Worksheet (Required)

| Value driver | Est. annual $ | Evidence |
|--------------|---------------|----------|
| Brand / lower CAC | | |
| Ad fund (attributable leads) | | |
| Vendor / COGS savings | | |
| Tech platform (replacement cost) | | |
| Training / labor efficiency | | |
| Other ops support | | |
| **Total quantified value** | | |
| **Total recurring fees** | | royalty + ad + tech + mandatory |
| **Net royalty value** | | value − fees |
| Net ≥ $0? | Pass / Fail | |

## Multi-Unit Scale (Required Fields)

| Field | Value |
|-------|-------|
| Franchisees with 2+ units | |
| Active area developers | |
| Avg units per franchisee | |
| Median per-unit owner profit (est.) | |
| Units needed for portfolio profit target | |
| ADA available to new operator? | Y / N |

---

## Scorecard Template

```markdown
# [Brand / Unit Name] — Franchise Scorecard
**Date:** YYYY-MM-DD
**Entry path:** A (acquire existing) / B (resale) / C (greenfield)
**Sector:** 
**Units:** X locations — [cities]
**Portfolio SDE / per-unit SDE:** $X / $Y
**Asking price / implied multiple:** 
**Royalty + ad fund + tech fees:** X% of gross

## Pre-Diligence Kill List
| Item | Pass / Unknown / Fail | Notes |
|------|----------------------|-------|
| ... | | |

## Dimension Scores

| Dimension | Score (1-5) | Weight | Weighted | Notes |
|-----------|---------------|--------|----------|-------|
| Unit economics | | 22% | | |
| Royalty value exchange | | 15% | | |
| System health (Item 20) | | 17% | | |
| Franchisor quality | | 10% | | |
| Brand & market | | 10% | | |
| Multi-unit scale path | | 14% | | |
| Operator fit | | 12% | | |
| **TOTAL** | | | **/100** | |

## Recommendation: Pass / Borderline / Pursue

### Rationale (3-5 bullets)
- 

## Key Risks
- 

## Missing Data (would change score if known)
- 

## Validation Call Summary
| Franchisee | Would buy again? | vs. Item 19 | Notable quote |
|------------|------------------|-------------|---------------|
| | | | |
```

---

## Calibration Notes

- **Kill it before QoE.** Run kill list first — 3+ Fails or any Major fail → Pass regardless of weighted score.
- **Multi-unit scale is a Major fail** if the system has zero multi-unit franchisees and zero area developers (see `config/search-mandate.md`). Cap Multi-unit scale path at **1** and recommendation at **Pass**.
- **Item 19 is not gospel.** Cap Unit economics at **2** if validation calls contradict Item 19 by >20%.
- **Fee load matters.** A unit doing $800K revenue with 18% total fees needs materially higher gross margin than an independent SMB — penalize Royalty value exchange and Unit economics if fees >12%.
- **Royalty is not the whole fee stack.** Score Royalty value exchange on **total recurring fees** (royalty + ad fund + local ad + tech) vs. quantified CAC + OpEx savings. Cap at **2** if net value < −$25K/yr at median revenue.
- **Don't pay SMB multiples.** Franchise SDE at 5x is usually a Pass unless multi-unit with territory and 70+ score.
- **Borderline (55–69)** gets validation calls and unit P&Ls — not attorney spend unless Item 19 holds.
- **Greenfield (Path C)** — cap total score at **65** unless Item 19 is audited and 5+ validation calls confirm ramp timeline.

---

## Recommendation Thresholds

| Score | Recommendation | Action |
|-------|----------------|--------|
| <55 | **Pass** | One-paragraph post-mortem in `outputs/franchises/<slug>/` |
| 55–69 | **Borderline** | Complete validation calls + unit P&Ls; generate diligence questions |
| 70+ | **Pursue** | LOI contingent on franchisor approval; franchise attorney review; unit QoE |

Same override rules as `franchise-evaluation.md`: automatic exclusions and Major kill-list fails trump score.
