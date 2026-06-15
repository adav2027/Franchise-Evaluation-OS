# Franchise Red Flags — Automatic Pass Triggers

If any of these are present and not credibly mitigated, default to **Pass** unless explicitly overridden.

*Supplements the kill list in `franchise-evaluation.md`.*

---

## System Health (Item 20)

- **Net unit closures** 2+ consecutive years with no turnaround plan
- Closure rate **>10%** of installed base in any single year
- **Transfers exceed openings** — franchisees exiting faster than new ones join
- **Franchisee turnover** in validation calls: majority would not buy again
- Brand **removed from SBA Franchise Directory** (if financing-dependent)

## Financial Representations (Item 19)

- **No Item 19** and franchisor won't provide unit-level economics
- Item 19 based on **<10% of units** or only top performers disclosed
- Actual unit P&Ls **>20% below** Item 19 midpoints (revenue or SDE)
- Item 19 excludes **mandatory fees**, remodel reserves, or owner labor
- Franchisor uses **"gross sales"** representations without expense disclosure

## Franchisor Health (Item 21)

- Franchisor **operating losses** 2+ consecutive years without clear path
- Franchisor revenue **>50% from initial franchise fees** (sell franchises, not royalties)
- **Going-concern** or qualified audit opinion
- Deferred royalty programs or **franchisee fee holidays** masking system distress
- Recent **private equity roll-up** with aggressive unit sales targets (validate closure rates)

## Royalty Value (Fee Justification)

- **Net royalty value negative** >$25K/yr at median unit revenue — fees exceed demonstrable CAC + OpEx savings
- Franchisees report royalty is **"just for the name"** with no measurable lead or ops benefit
- **Ad fund** not audited, not spent locally, or franchisees can't attribute a single lead to national spend
- **Mandatory vendors (Item 8)** priced above independent market quotes
- Franchisees **routinely purchase outside** approved vendor list to save money
- **Vendor rebates** to franchisor disclosed or suspected with no pass-through savings
- Required **local ad spend duplicates** national fund with no incremental ROI
- Tech/platform fees for **legacy or mandatory systems** that would cost less to replace independently
- Franchisor won't provide **ad fund breakdown** or sample vendor pricing pre-LOI

## Fee Load & Hidden Economics

- Total recurring fees (royalty + ad fund + tech + platform) **>15% of gross**
- **Mandatory vendor rebates** to franchisor with no pass-through savings
- **Mandatory marketing spend** beyond ad fund with no co-op benefit
- **Transfer fee >15%** of resale price or mandatory remodel on every transfer
- **Renewal fee** that resets economics at end of initial term

## Litigation & Regulatory (Item 3)

- **Class action** by franchisees pending or settled in last 5 years
- Pattern of **franchisee vs. franchisor** litigation (>5 suits in 3 years)
- FTC, state AG, or **franchise registration** violations
- **FTC Franchise Rule** violations (incomplete FDD, missing disclosures)
- Material **Item 4 bankruptcy** by franchisor or key principals

## Multi-Unit Scale

Criteria from `config/search-mandate.md` → **Multi-unit mandate**.

- **Zero multi-unit franchisees** in system — 100% single-unit operators — **Major**
- **Zero area developers** with operating units as of FDD date
- **No Area Development Agreement** for qualified new operators — ADA only for existing franchisees after years in system
- **Franchisor policy** limiting owners to one unit per franchisee
- **Franchisor reacquiring** franchisee units (ROFR buybacks) faster than franchisees scale
- Path to **portfolio profit target** requires more units than `{{MAX_UNITS_FAIL_THRESHOLD}}` at median unit economics
- Validation calls confirm franchisor **won't approve** second unit or adjacent territory

## Territory & Competition

- **Non-exclusive territory** with documented encroachment by franchisor or other franchisees
- Franchisor operating **company-owned stores** in franchisee territories without compensation
- **Channel conflict** — franchisor selling direct to consumers in franchisee markets
- Territory sold but **no protected radius** — another unit can open next door

## Unit-Level (Path A Acquisition)

- Unit revenue **declining 2+ years** without market-wide explanation
- Seller is **franchisor-mandated exit** or lost franchise agreement
- **Lease <3 years remaining** without renewal option
- **Above-market rent** with no renegotiation path
- Seller won't provide **3 years tax returns** for unit
- **Customer concentration** >25% (e.g., single corporate contract location)

## Transfer & Approval

- Franchisor **history of rejecting** qualified resale buyers
- Approval contingent on **buyer signing new development agreement** (forced growth)
- **Personal guarantee** requirements beyond standard franchise agreement
- Seller demands **<2 weeks transition** on multi-unit operation

## Operator / Thesis Misfit

- Brand in **excluded sectors** per `config/search-mandate.md`
- Requires **licensed operator** (clinical healthcare, skilled trades) with no manager bench
- **High AI displacement risk** with no local differentiation allowed (if tracked in your mandate)
- Franchise agreement **prohibits** local digital marketing, pricing flexibility, or operational changes the operator needs (`config/operator-profile.md`)

## How to Use

1. Run **franchise kill list** (`franchise-evaluation.md`) on every FDD.
2. Flag automatic triggers here under **Key Risks** on the scorecard.
3. If **2+ automatic pass triggers** OR **3+ kill-list Fails** OR any **Major** fail → **Pass** regardless of total score.
4. Write a **one-paragraph post-mortem** in `outputs/franchises/<brand-slug>/` for every Pass.
