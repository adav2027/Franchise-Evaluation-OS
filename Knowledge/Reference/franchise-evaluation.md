# Franchise Evaluation Approach

**Context:** Template OS for evaluating franchise opportunities before LOI, site visit, or franchise fee deposit.  
**Customize:** `config/search-mandate.md`, `config/operator-profile.md` — all numeric thresholds and sector gates live there, not in this file.  
**Sources:** FTC Franchise Rule (FDD Items 1–23); SBA Franchise Directory

---

## Why Franchises (vs. Independent SMB)

| Dimension | Independent SMB (CIM) | Franchise greenfield | Franchise resale (Path A) |
|-----------|----------------------|----------------------|---------------------------|
| **Capital question** | Buy proven unit SDE (Path A thresholds in config) | Fund build + ramp (Item 7) | Buy unit SDE + transfer |
| **Capex screen** | Low remodel risk at transfer | Per-unit investment & portfolio math (config) | Remodel risk; no greenfield buildout |
| **Primary metric** | Per `config/search-mandate.md` → Path A | Cash to open + portfolio target (config) | Per-unit SDE (config) |
| **Diligence doc** | CIM, tax returns | FDD Items 7, 19, 20 | FDD + unit P&Ls + transfer terms |

**Best franchise fit:** Multi-unit brands in **your active sectors** (`config/search-mandate.md`) where the franchisor playbook accelerates growth and **your operator levers** (`config/operator-profile.md`) — pricing within guidelines, digital marketing, scheduling, ops, CX — add value without requiring you to perform licensed craft work full-time.

**Poor fit:** Excluded sectors in your mandate, **commercial GC / heavy construction** (if listed), franchisors with litigation-heavy Item 3, or systems where franchisees cannot influence local growth levers. **Do not reject franchise greenfield using resale capex rules** — use Path C investment criteria in your mandate.

---

## Capital Criteria — Do Not Mix Paths

| Path | Document | What you're funding |
|------|----------|---------------------|
| **Greenfield franchise** | `config/search-mandate.md` → Path C; details below | Item 7 buildout + ramp liquidity |
| **Buy existing franchise unit** | `config/search-mandate.md` → Path A; details below | Unit SDE + transfer; remodel risk only |

---

## Multi-Unit Scale Mandate

**Configure in** `config/search-mandate.md` → **Multi-unit mandate** and **Portfolio profit target**.

The franchise path must support owning **multiple units and territories** and scaling to your **portfolio profit target** (annual owner profit after fees, before debt).

If `{{SINGLE_UNIT_OK}}` is No: single-unit-only systems default to **Pass** unless other scores overwhelmingly compensate (rare).

### Profit scale math (back-of-envelope)

`Units needed = portfolio profit target ÷ conservative per-unit owner profit`

Use **conservative** per-unit profit (median Item 19 or validation-call actuals, not top quartile). If units needed exceeds `{{MAX_UNITS_FAIL_THRESHOLD}}` in your mandate, treat **Multi-unit scale** as **Fail (Major)**.

### What to pull from the FDD

| Source | What to check |
|--------|---------------|
| **Item 1 / Item 17** | Area Development Agreement (ADA) terms; multi-unit approval criteria |
| **Item 5** | Multi-unit or development fee discounts |
| **Item 12** | Territory size, exclusivity, development area rights |
| **Item 20 + Exhibit D/G** | Count franchisees with **2+ open units**; list **area developers**; average units per franchisee |
| **Item 19** | Per-unit economics at median — enough to support portfolio math above |
| **Validation calls** | Ask multi-unit owners (or franchisor) how approval, capital, and management bench work |

### Reference fail pattern (multi-unit scale)

Illustrative pattern — not a specific brand:

- **100% single-unit operators** — average units per franchisee ≈ 1.0
- **Zero area developers** with operating units
- Development agreements only for **existing** franchisees, not new multi-unit entrants
- Median unit profit requires **more units than your `{{MAX_UNITS_FAIL_THRESHOLD}}`** with no proven multi-unit operator

**Result:** Fails **Multi-unit scale** kill list (Major). Pass despite strong brand or unit-level margins.

---

## Three Entry Paths — Evaluate Separately

### Path A: Acquire Existing Franchise Operation (Primary)

Buy one or more operating units from a retiring or exiting franchisee. Closest to ETA search — evaluate **unit SDE** plus **system quality**.

**Primary documents:** FDD, franchise agreement, 3 years unit P&Ls, tax returns, lease assignments, franchisor transfer approval terms.

### Path B: Resale of Recently Opened Unit

Franchisee exit within 24 months. Higher risk — often signals unit economics or operator mismatch. Default **Pass** unless failure cause is documented and unrelated to market (e.g., health exit, confirmed bad operator).

### Path C: Greenfield / Multi-Unit Development

Sign development agreement for new territories. Startup risk — no historical SDE. Evaluate **Item 19**, franchisor support, territory demographics, and buildout cost vs. ramp timeline. Only pursue if Path A pipeline is thin and Item 19 + validation calls support conservative pro forma.

**Default posture:** Prioritize **Path A** when resale units are available. Use Path C when Item 19 + validation support conservative pro forma **and** territories exist in your **target geography** (`config/search-mandate.md`).

---

## Pre-Screen — Thesis Fit (Before FDD Deep Dive)

Same exclusions as `config/search-mandate.md`:

| Gate | Pass | Fail |
|------|------|------|
| **Sector** | Brand aligns with **active / conditional sectors** in `config/search-mandate.md` | Brand in **excluded sectors** in your mandate |
| **Geography** | Units or territories in **target geography** or credible expansion path | No presence and no territory available in your market |
| **Operator craft** | Operable without deep licensed expertise; franchisor provides training | Requires **operator** to perform licensed clinical/skilled trade work (per `config/operator-profile.md`) |
| **AI profile** | AI upside in ops/CX/marketing; low displacement risk | High displacement, no upside |
| **Franchisor litigation** | Item 3 shows routine or minimal disputes | Material franchisor-franchisee litigation, class actions, or regulatory action |
| **SBA 7(a) eligibility** | Listed in local SBA Franchise Directory — `eligible_standard` or `eligible_with_addendum` (run `scripts/check-sba-franchise-eligibility.py`) | `not_listed`, `ineligible`, or `disaster_assistance_only` — **Major** for greenfield |

If any **Fail** → **Pass** before reading the full FDD.

---

## Pre-Diligence Kill List (Franchise)

Run on **FDD + initial franchisor/franchisee calls** before LOI or site visit. Mark **Pass / Unknown / Fail**. **3+ Fail** or any **Major** fail → default **Pass**.

| Gate | Pass | Fail |
|------|------|------|
| **Item 20 health** | Net unit growth or stable base; closures <10% of base over 3 years | Closures exceed openings 2+ consecutive years; accelerating closures — **Major** |
| **Item 19 credibility** | Representations exist; methodology clear; ask vs. actual unit P&Ls within 20% | No Item 19; or actual units materially underperform stated ranges — **Major** |
| **Franchisor financials (Item 21)** | Audited statements; franchisor solvent; not dependent on franchise fee revenue alone | Franchisor losses 2+ years, going-concern language, or deferred royalty programs masking distress — **Major** |
| **Total recurring fees** | Royalty + ad fund + tech/platform fees ≤12% of gross revenue | Combined fees >15% of gross with thin unit margins — **Major** |
| **Unit SDE (Path A)** | Meets **Path A** thresholds in `config/search-mandate.md` | Borderline per mandate | Below mandate without credible 12-month fix |
| **Transfer approval** | Franchisor transfer process documented; no unusual rejection history | Franchisor veto history, punitive transfer fees (>15% of deal), or mandatory remodel capex on transfer |
| **Territory rights** | Exclusive or protected territory; encroachment policy clear | Non-exclusive territory with documented encroachment; corporate stores competing in franchisee territory |
| **Lease / real estate** | Assignable lease; term ≥franchise term; market rent | Short remaining term; above-market rent; landlord refusal to assign |
| **Seller motivation (Path A)** | Coherent exit; willing transition ≥30 days | Distress sale; franchisor-forced exit; seller won't support handoff |
| **Validation calls** | 3+ franchisee calls (success + struggling) completed; patterns consistent | Franchisor blocks franchisee contact; all references cherry-picked |
| **Multi-unit scale** | Meets **multi-unit mandate** in `config/search-mandate.md` (multi-unit owners / area developers / ADA / portfolio math) | See mandate borderline rules | Fails mandate — **Major** |
| **Royalty value exchange** | Quantified franchisor value **≥ total recurring fees** at median unit revenue **OR** validation calls cite specific CAC/OpEx savings that credibly offset fees | Fees clearly exceed demonstrable value; mandatory vendors above market; ad fund with no local lead impact; franchisees say royalty isn't earned — **Major** if fees >12% and net value negative |

**Pre-LOI bar:** Answer **9+ of 12** from FDD Items 1, 3, 6, 7, 8, 9, 11, 12, 17, 19, 20, 21 + Exhibit franchisee list + royalty value worksheet + intro calls. Unknowns go on scorecard — not neutral.

### Multi-Unit Scale — Scoring Detail

| Result | Criteria |
|--------|----------|
| **Pass** | System has **proven multi-unit operators** per your mandate; franchisor grants ADA or successive units for qualified new operators; **target geography** has whitespace for planned units; conservative portfolio math meets **profit target** |
| **Borderline** | ADA exists and franchisor is open, but multi-unit proof is thin; validate before franchise fee |
| **Fail (Major)** | **Zero multi-unit franchisees** and **zero area developers**; one-unit-per-owner policy; no ADA path to your **unit count target** |

**Document on every scorecard:** Multi-unit owners count | Area developers count | Avg units/franchisee | Units needed for profit target | ADA available to new operator? (Y/N)

---

## FDD Review Checklist (Item by Item)

Use this as a structured read — not every item changes the decision, but Items 3, 7, 9, 12, 17, 19, 20, 21 are decision-critical.

| Item | What to extract | Decision impact |
|------|-----------------|-----------------|
| **1 — Franchisor & affiliates** | Corporate structure, related brands, acquisition history | Complexity, conflict of interest |
| **2 — Business experience** | Leadership tenure, franchise experience | Stable leadership vs. churn |
| **3 — Litigation** | Pending and past suits with franchisees | **Major** if material class actions or pattern of disputes |
| **4 — Bankruptcy** | Franchisor or principal bankruptcies | **Major** if recent |
| **5 — Initial fees** | Franchise fee, territory fee, multi-unit discounts | Upfront capital; compare to resale price |
| **6 — Other fees** | Royalty %, ad fund %, tech fees, training, renewal | Recurring drag on SDE |
| **7 — Initial investment** | Low/high range; buildout, equipment, working capital | Greenfield feasibility |
| **8 — Restrictions on sources** | Mandatory vendors, rebates to franchisor | Hidden margin extraction |
| **9 — Franchisee obligations** | Operating hours, remodel cycles, mandatory spend | Capex surprises post-close |
| **10 — Financing** | Franchisor-offered financing | Red flag if franchisor is also lender |
| **11 — Franchisor assistance** | Pre-opening and ongoing support | Quality of playbook |
| **12 — Territory** | Exclusive vs. non-exclusive; overlap rules | Defensibility of location economics |
| **13 — Trademarks** | Registration status, disputes | Brand legal risk |
| **14–16 — Patents, participation, restrictions** | Corporate store competition, channel conflict | Can franchisor compete with you? |
| **17 — Renewal/termination/transfer** | Transfer fees, approval criteria, termination triggers | Deal structure and exit liquidity |
| **18 — Public figures** | Endorsement dependencies | Celebrity risk |
| **19 — Financial performance** | Revenue/cost/SDE ranges; sample size; exclusions | **Core economics** — validate against actual units |
| **20 — Outlets** | Openings, closings, transfers by year | System health trend |
| **21 — Financial statements** | Franchisor balance sheet and P&L | Franchisor viability |
| **22 — Contracts** | Franchise agreement, lease, supply agreements | Read before LOI |
| **23 — Receipts** | Acknowledgment of FDD receipt | Process compliance |

---

## Financial Criteria (Path A — Acquire Existing Franchise Unit)

*Apply thresholds from `config/search-mandate.md` → **Path A — Resale / existing unit**.*

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **Portfolio SDE** | Within mandate range | Edge of range | Outside mandate |
| **Per-unit SDE** | ≥ mandate minimum with stable 3-year trend | Below minimum with growth plan | Below minimum or declining 2+ years |
| **SDE margin** | ≥15% of unit revenue after all fees | 10–15% | <10% without fix path |
| **Revenue trend (unit)** | Flat to growing | Mild decline, explainable | Declining 2+ years |
| **Add-backs** | <20% of SDE; documented | 20–30% | >30% or owner comp below market |
| **Capex / remodel at transfer** | No mandatory remodel within 24 months | Remodel required but budgeted | Mandatory remodel >1 year SDE |
| **Working capital** | 2–3 months operating expenses post-close | Tight | Cash trap at close |
| **Implied multiple** | ≤3.5x SDE for single unit; ≤4x for multi-unit portfolio | 3.5–4.5x | >4.5x without growth moat |
| **Fee load** | Total recurring fees ≤12% of gross | 12–15% | >15% with thin margins |

*Franchise multiples are typically lower than independent SMB (3–4x vs. 4–6x) because of royalty drag and transfer restrictions. Do not pay independent-SMB multiples for franchise SDE.*

---

## Investment Criteria (Path C — Greenfield / Multi-Unit Development)

*Apply thresholds from `config/search-mandate.md` → **Path C — Greenfield** and tables below. Item 7 is source of truth; validate with franchisor and franchisee calls.*

### Per-unit investment (Item 7)

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **All-in initial investment** (mid estimate) | Within mandate **per-unit max** | Borderline band in mandate | Above mandate max without validation proof |
| **Cash equity at open** | Within mandate **equity range** | Borderline | Above mandate without fee relief |
| **Working capital buffer** | Meets mandate minimum | Tight | Below mandate minimum |
| **TI / landlord offset** | Documented allowance reduces net cash | Partial TI | No TI; full buildout from equity |

**Planning defaults:** Model SBA financing if eligible per directory; stress **liquidity** (runway months) in year 1, not only DSCR.

### Portfolio scale math

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **Total capital to portfolio profit target** | ≤ mandate **max portfolio capital** | Borderline band | > mandate max |
| **Units required** (conservative per-unit profit) | ≤ mandate **max units** | Borderline | > mandate **max units fail** threshold |
| **Time to stabilization** | ≤ mandate target months | Borderline | Exceeds mandate or unmodeled |
| **Per-unit owner profit (conservative)** | Within mandate range | Low end | Below mandate minimum |

### Path C kill gates (capital-specific)

Mark **Fail** on greenfield if any (also see mandate **Path C kill gates**):

- **SBA 7(a) not eligible** per `scripts/check-sba-franchise-eligibility.py` when you require SBA — **Major**
- All-in per unit above mandate max without substantiated unit economics
- Portfolio path to profit target exceeds **max portfolio capital**
- Mandatory spend **> fee load fail %** during ramp with no offsetting value
- No financing path and equity above mandate **first-unit equity max**

---

## Royalty Value Exchange (What You Get for the Fees)

**Core question:** If you paid **zero royalty** and built this yourself, what would you spend on brand, marketing, technology, vendors, training, and ops support? If that number is **less than total recurring fees**, you are paying a tax — not buying a system.

Run this on **every FDD** before Pursue. Document in `outputs/franchises/<slug>/royalty-value.md` or on the scorecard.

### Step 1 — Total Fees (Cash Out)

| Fee | Typical source | Annual cost @ $600K revenue |
|-----|----------------|----------------------------|
| Royalty | Item 6 | e.g., 7% = **$42,000** |
| National / brand ad fund | Item 6 | e.g., 2–3% = **$12,000–$18,000** |
| Required local ad spend | Item 6, Item 11 | e.g., 3% = **$18,000** |
| Tech / platform (POS, CRM, proprietary system) | Item 6 | e.g., **$3,000–$6,000/yr** |
| Copyright / licensing / other mandatory | Item 6, Item 8 | Variable |
| **Total recurring fees** | | **Sum all** — compare to ≤12% pass threshold |

*Ad fund and local ad are often **separate** from royalty — don't evaluate royalty in isolation.*

### Step 2 — Quantified Value (Cash In or Cost Avoided)

Score each driver **Pass / Unknown / Fail** and estimate **annual $ value at median unit revenue**.

#### A. Customer acquisition (lower CAC)

| Driver | FDD items | What to verify | Est. value method |
|--------|-----------|----------------|-------------------|
| **Brand awareness** | Item 1, 13 | Local unaided awareness; branded search volume; referral % | Compare CAC vs. independent music school / competitor — $ saved per enrollment |
| **National / regional ad fund** | Item 6, 11, 21 | Audited fund? $ spent per unit? Digital vs. brand-only? | (Fund $/unit) × attributable lead % from validation calls |
| **Lead gen & enrollment system** | Item 6, 11 | CRM, website, scheduling, trial-lesson funnel included? | Replacement cost if bought independently (HubSpot + Mindbody + web) |
| **Grand opening playbook** | Item 7, 11 | $25K required — does franchisor creative/media reduce trial cost? | Ramp-month enrollment lift vs. independent benchmark |
| **Local marketing assets** | Item 11 | Templates, SEO, social, community events | Agency/freelancer cost avoided |

**Pass:** Franchisees report **meaningful brand-driven demand** (not 100% owner-hustle) OR ad fund generates trackable leads OR included tech replaces $15K+/yr in martech.

**Fail:** Franchisees say "all leads are local/grassroots"; ad fund is opaque; you could replicate marketing stack for less than ad fund + royalty.

#### B. Operational cost reduction

| Driver | FDD items | What to verify | Est. value method |
|--------|-----------|----------------|-------------------|
| **Vendor / purchasing program** | Item 8 | Mandatory vs. recommended suppliers; volume pricing on curriculum, equipment, insurance | Quote same SKUs independent vs. franchisor program — $ saved on COGS + capex |
| **Technology stack** | Item 6, 11 | Scheduling, billing, curriculum delivery, reporting | Build/buy vs. included fees |
| **Training & turnover** | Item 11 | Initial + ongoing training; instructor certification | Reduced ramp time, lower bad hires — $/instructor avoided |
| **Ops manual & field support** | Item 11 | Business consultant visits, KPI benchmarks, labor models | GM salary you don't need, or hours owner doesn't work |
| **Real estate / lease support** | Item 7, 11 | Approved brokers, lease review, prototype plans | Legal/broker fee avoided; bad-lease risk reduced |
| **Insurance / benefits** | Item 8 | Group programs if any | Premium delta vs. independent |

**Pass:** Item 8 vendors are **at or below market** with documented savings, OR multi-unit operators cite ops efficiencies from system.

**Fail:** Mandatory vendors **above market** with rebates to franchisor (Item 8); franchisees routinely buy outside system to save money.

### Step 3 — Net Royalty Value

```
Net royalty value = (Quantified CAC savings + Quantified OpEx savings)
                    − (Total recurring fees including ad + tech)
```

| Result | Criteria |
|--------|----------|
| **Pass** | Net value **≥ $0** at median unit revenue on conservative assumptions |
| **Borderline** | Net value slightly negative but strong intangible brand in target demo; validate on calls |
| **Fail (Major)** | Net value **< −$25K/yr** at median revenue **OR** fees >12% with no attributable CAC/OpEx benefit |

**Example (@ $600K revenue, 7% royalty + 6% ad + $3K tech = $81K fees):**
- Brand + ad fund attributable enrollments saving $35K in paid CAC
- Vendor program saving $8K on curriculum/equipment
- Tech stack replacement cost $12K
- Training/support worth $10K in labor
- **Total value $65K − $81K fees = −$16K** → **Borderline/Fail** unless validation calls show higher attribution

### FDD Items for Royalty Value (Read Together)

| Item | Why it matters |
|------|----------------|
| **6 — Other fees** | Full fee stack — royalty is only one line |
| **8 — Restricted sources** | Vendor mandates and franchisor rebates |
| **11 — Assistance** | What franchisor actually provides ongoing |
| **19 — Financial performance** | Marketing $/unit in chart; compare to ad fund contribution |
| **21 — Financial statements** | Ad fund audited? How much national spend per franchisee? |

### Validation Questions (Royalty-Specific)

1. "What % of new students come from **brand/national marketing** vs. your local spend?"
2. "If you left the system, what would you **miss** — and what would you **not miss**?"
3. "Are **mandatory vendors** cheaper than what you could source? By how much?"
4. "What does the **ad fund** actually buy for your location — show me last quarter?"
5. "What **software** is included — what would it cost to replace?"
6. "Does field support **reduce your labor** or is it mostly compliance checks?"

**Red flag answers:** "We pay royalty for the name and nothing else," "I buy supplies elsewhere to save money," "national ads run in markets we don't serve," "mandatory legacy system is outdated but required."

---

## System Quality (Franchisor & Brand)

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **Item 20 trend** | Net positive unit growth 3-year | Flat | Net closures accelerating |
| **Franchisee satisfaction** | Validation calls: 2+ would buy again | Mixed | Majority regret purchase |
| **Training & support** | Initial + ongoing; field support; ops manual current | Adequate but thin | Under-resourced; high franchisee complaints |
| **Marketing fund** | Co-op or national spend with local activation; audited fund | Some local flexibility | Mandatory spend with no local impact |
| **Innovation** | System updates (tech, curriculum, services) in last 24 months | Slow | Stagnant brand; losing to independents |
| **Category tailwinds** | Growing category (kid enrichment, pet services) | Stable | Declining or fad-dependent |

---

## Operator Fit

Score against `config/operator-profile.md`. Franchise adds constraints — assess levers **within franchisor guidelines**.

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **Year-1 levers** | Operator can pull levers listed in profile within franchise rules | Some levers; approval delays | No local control; pure compliance role |
| **Multi-unit upside** | Meets multi-unit mandate; path to profit target in ≤ mandate max units | Thin multi-unit proof | Single-unit-only; profit target needs too many units |
| **Modernization story** | Under-digitized system; upside from operator's tech/ops strengths | Partial | Franchisor mandates legacy stack |
| **Background fit** | Aligns with operator sector strengths in profile | Adjacent | Misaligned sector or craft dependency |

**Sweet spot pattern:** Multi-unit systems where the operator runs P&L and growth, franchisor provides brand/training/compliance, and digital modernization is an allowed local advantage.

---

## Deal Structure & Financing

| Criterion | Pass | Borderline | Fail |
|-----------|------|------------|------|
| **Franchisor approval** | Transfer criteria clear; pre-approval conversation positive | Approval uncertain | Known rejection pattern |
| **Transfer fees** | Documented; <10% of purchase price | 10–15% | >15% or mandatory remodel on top |
| **Seller transition** | ≥30 days (90 days for multi-unit) | 2–4 weeks | No transition |
| **Seller note** | ≥10% on transition-heavy deals | Smaller note | All-cash demand, no support |
| **Lease assignment** | Landlord consent obtained or likely | Pending | Refused |
| **SBA eligibility** | Brand on SBA Franchise Directory; 7(a) viable | Directory pending | Ineligible; no conventional path |
| **Financing stress** | DSCR ≥1.5x at -10% revenue | Tight at downside | Breaks at modest stress |

**Financing note:** SBA 7(a) can finance franchise acquisition (business acquisition + franchise fee if greenfield). Check [SBA Franchise Directory](https://www.sba.gov/document/support-franchise-directory) for brand eligibility. Personal guarantee still applies.

---

## Pass / Borderline / Pursue Logic

- **Pass:** Any thesis exclusion OR any Fail above OR weighted score <55 OR **3+ kill-list Fails** OR any **Major** kill-list fail
- **Borderline:** Score 55–69 OR missing Item 19 / unit P&Ls but system strategically interesting AND ≤2 kill-list Fails AND multi-unit scale not a Major fail
- **Pursue:** Score 70+ AND thesis fit AND economics in mandate range AND geography fit AND kill list clears AND **credible multi-unit path to portfolio profit target** AND validation calls support FDD narrative

---

## Diligence Sequence (Franchise)

| Stage | Activities | Spend |
|-------|------------|-------|
| **1. Triage** | Thesis screen, FDD Items 3/19/20/21, kill list | $0 |
| **2. Validation** | 3–5 franchisee calls (franchisor-provided + independent), unit site visit | Time only |
| **3. Unit economics** | 3 years unit P&Ls, tax returns, lease, royalty statements | $0–$2K |
| **4. LOI** | Contingent on franchisor approval, lease assignment, SDE verification | Legal draft |
| **5. Confirmatory** | QoE on unit financials, franchise attorney review of agreement | $10K–$25K |

**Kill it before QoE** — same discipline as CIM search. If Item 19 doesn't survive validation calls, stop.

---

## Validation Call Script (15 Minutes)

Ask franchisees the franchisor didn't hand-pick (use Item 20 list, LinkedIn, site visits):

1. Would you buy this franchise again? Why or why not?
2. How do actual unit economics compare to Item 19 (or franchisor pro forma)?
3. What's the real all-in cost beyond the FDD ranges?
4. How responsive is field support? Last time you needed help?
5. Any mandatory spend surprises (remodel, tech, marketing)?
6. Territorial protection — has franchisor or another franchisee encroached?
7. If selling today, what would you expect to get (multiple)?
8. What breaks at 10% revenue downturn?
9. **What do you get for the royalty?** What would you have to spend if you weren't in the system?
10. Are **mandatory vendors** cheaper than alternatives? Does the **ad fund** produce local leads?

**Red flag answers:** "I haven't made money in 2 years," "corporate competes with us," "mandatory remodel bankrupted my cushion," "they sue franchisees," "royalty is a tax," "we buy outside the system to save money."

---

## Comparison to CIM Workflow

| CIM workflow | Franchise equivalent |
|--------------|---------------------|
| `inbox/` PDF drop | Save FDD + unit financials to `inbox/franchises/<brand-slug>/` |
| `review-cim` skill | Manual FDD review using this doc + `franchise-scoring-rubric.md` |
| `outputs/<slug>/scorecard.md` | `outputs/franchises/<brand-slug>/scorecard.md` |
| `diligence-questions.md` | `diligence-questions.md` (franchise themes below) |
| `financial-summary.md` | Unit-level SDE build + fee load analysis |
| `cim-review-summary.csv` | Add franchise tab or separate `franchise-review-summary.csv` |

---

## Diligence Question Themes (Franchise-Specific)

### Pre-LOI
- Walk through **royalty value**: what does the ad fund buy locally? Are Item 8 vendors at or below market? What's included tech worth?
- How many franchisees own **2+ units**? How many **area developers**? Will you grant an **ADA** to a qualified new operator?
- At **median unit profit**, how many units to reach **portfolio profit target** (`config/search-mandate.md`)?
- Walk through Item 20 — why did [X] units close last year?
- Item 19 methodology — what's excluded? How many units in sample?
- Transfer approval: has franchisor ever rejected a qualified buyer?
- Mandatory remodel cycle and estimated cost per unit?
- Total effective fee load (royalty + ad + tech + rebates) as % of gross?

### Royalty Value
- Provide **ad fund financials** or per-unit marketing spend breakdown for last fiscal year
- List **mandatory vendors** with sample pricing vs. independent quotes (curriculum, equipment, insurance)
- What **technology** is included in fees — replacement cost if independent?
- CAC benchmark: cost per new enrollment system-wide vs. local independent competitor
- Any **vendor rebates** to franchisor from franchisee purchases (Item 8)

### Unit Economics
- 3 years unit-level P&Ls — reconcile to tax returns
- Royalty and ad fund payment history — any deferred or disputed?
- Customer acquisition cost and payback period per location
- Labor model — % of revenue; turnover rate
- Same-store revenue trend for acquired units

### Franchisor Relationship
- Recent franchisee advisory council feedback
- Pending litigation (Item 3) — ask franchisor directly
- Corporate store strategy — will they open in my territory?
- Contract renewal terms — what changes at renewal?

### Deal Structure
- Transfer fee and training fee for buyer
- Lease assignment status and remaining term
- Seller transition plan and non-compete (franchise + personal)
- Working capital peg at close

---

## Stress-Test Questions (Before Pursue)

1. Do unit economics survive **+200 bps fee increase** or **-10% revenue**?
2. Is **Item 19** within 20% of actual unit performance?
3. Can you get **3 honest franchisee references** outside franchisor's list?
4. How many franchisees own **2+ units**? Any **area developers**? Will franchisor grant you an ADA as a new operator?
5. At **median unit profit**, how many units to hit **portfolio profit target**? Realistic in your markets within your timeline?
6. What is **transfer liquidity** — can you sell units or the portfolio in your hold period? At what multiple?
7. Does franchisor financial health (Item 21) support continued support?
8. What **modernization levers** can the operator pull within franchise guidelines (`config/operator-profile.md`)?
9. Is the brand on the **SBA Franchise Directory**?
10. What would a **one-paragraph post-mortem** say if this fails?

---

## Sector shortlist (examples)

Use **your active sectors** in `config/search-mandate.md` — not this table — for pass/fail. Below are **example categories** other operators research:

| Category | Example subsectors | Due-diligence notes |
|----------|-------------------|---------------------|
| **Kid activities / enrichment** | STEM, tutoring, swim, gymnastics | Recurring enrollment; watch labor and facility costs |
| **Pet services** | Grooming, boarding, daycare | High repeat; verify litigation history |
| **Home services** | HVAC, pest, lawn, cleaning, exterior | Route/contract revenue; owner-as-tech vs. management model |
| **Education / certification** | Test prep, coding camps | Verify closure rates |
| **Personal services (selective)** | Fitness, non-medical wellness | Avoid fad brands; check capex |
| **Senior / family services** | Non-clinical home services | Verify regulatory scope |

**Hard avoid:** Whatever you list under **excluded sectors** in your mandate.

---

## Next steps to operationalize

1. **Complete** `config/search-mandate.md` and `config/operator-profile.md` from templates.
2. **Build a watchlist** — brands in your active sectors; pull FDDs via [fdd-sourcing.md](fdd-sourcing.md) (Wisconsin DFI is the fastest free registry for samples).
3. **Set up** `inbox/franchises/` for FDD storage.
4. **Run first scorecard** using `franchise-scoring-rubric.md` and `.claude/skills/review-franchise/`.
5. **Compare paths** — if franchise unit economics net below your alternatives at the same risk, favor the better path unless the system de-risks ops materially.
