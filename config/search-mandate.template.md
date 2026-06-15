# Search Mandate

> **Setup:** This file is created from `search-mandate.template.md` when you run `./scripts/setup.sh`.  
> Replace every `{{PLACEHOLDER}}` below. Framework docs (`franchise-evaluation.md`, rubric, red flags) read thresholds **from this file** — not hardcoded defaults.

---

## Identity

| Field | Your value |
|-------|------------|
| **Entity / searcher name** | {{YOUR_ENTITY_NAME}} |
| **Target geography** | {{YOUR_GEOGRAPHY}} |
| **Multi-unit portfolio profit target** (annual owner profit after fees, before debt) | {{PORTFOLIO_PROFIT_TARGET}} |

---

## Sector focus

### Active sectors (in scope)

- {{ACTIVE_SECTOR_1}}
- {{ACTIVE_SECTOR_2}}
- {{ACTIVE_SECTOR_3}}
- {{ADD_MORE_SECTORS_AS_NEEDED}}

### Conditional sectors

- {{CONDITIONAL_SECTOR_1}} — define criteria: {{CONDITIONAL_SECTOR_1_CRITERIA}}

### Excluded sectors (hard no)

- {{EXCLUDED_SECTOR_1}}
- {{EXCLUDED_SECTOR_2}}
- {{EXCLUDED_SECTOR_3}}

---

## Multi-unit mandate

| Setting | Your value |
|---------|------------|
| **Single-unit-only acceptable?** | {{SINGLE_UNIT_OK}} (recommended: No) |
| **Max units to reach portfolio target** | {{MAX_UNITS_FOR_PORTFOLIO}} (recommended: 5) |
| **Fail if units required exceeds** | {{MAX_UNITS_FAIL_THRESHOLD}} (recommended: 7) |

---

## Path A — Acquire existing franchise unit (resale)

| Metric | Pass | Borderline | Fail |
|--------|------|------------|------|
| **Per-unit SDE** | {{PATH_A_UNIT_SDE_PASS}} | {{PATH_A_UNIT_SDE_BORDERLINE}} | {{PATH_A_UNIT_SDE_FAIL}} |
| **Portfolio SDE** | {{PATH_A_PORTFOLIO_SDE_PASS}} | {{PATH_A_PORTFOLIO_SDE_BORDERLINE}} | {{PATH_A_PORTFOLIO_SDE_FAIL}} |
| **Implied multiple (per unit)** | ≤{{PATH_A_MULTIPLE_PASS}} | {{PATH_A_MULTIPLE_BORDERLINE}} | >{{PATH_A_MULTIPLE_FAIL}} |
| **Total recurring fees** | ≤{{FEE_LOAD_PASS_PCT}}% gross | {{FEE_LOAD_BORDERLINE_PCT}}% | >{{FEE_LOAD_FAIL_PCT}}% |

---

## Path C — Greenfield / multi-unit development

| Metric | Pass | Borderline | Fail |
|--------|------|------------|------|
| **All-in per unit (Item 7 mid)** | {{PATH_C_ALLIN_PASS}} | {{PATH_C_ALLIN_BORDERLINE}} | {{PATH_C_ALLIN_FAIL}} |
| **Cash equity at open** (after SBA/TI) | {{PATH_C_EQUITY_PASS}} | {{PATH_C_EQUITY_BORDERLINE}} | {{PATH_C_EQUITY_FAIL}} |
| **Working capital buffer** | {{PATH_C_WC_PASS}} | {{PATH_C_WC_BORDERLINE}} | {{PATH_C_WC_FAIL}} |
| **Total portfolio capital to target** | ≤{{PATH_C_PORTFOLIO_CAP_PASS}} | {{PATH_C_PORTFOLIO_CAP_BORDERLINE}} | >{{PATH_C_PORTFOLIO_CAP_FAIL}} |
| **SBA 7(a)** | Listed (standard or addendum) | Review with lender | Not listed / ineligible |

---

## Scoring thresholds

| Metric | Value |
|--------|-------|
| **Pass** (total score below) | <{{SCORE_PASS_MAX}} |
| **Borderline** | {{SCORE_BORDERLINE_MIN}}–{{SCORE_BORDERLINE_MAX}} |
| **Pursue** | ≥{{SCORE_PURSUE_MIN}} |

---

## Operator fit (summary)

List 3–5 value-add levers you bring (see full detail in `config/operator-profile.md`):

1. {{OPERATOR_LEVER_1}}
2. {{OPERATOR_LEVER_2}}
3. {{OPERATOR_LEVER_3}}

**Not willing to be:** {{OPERATOR_HARD_NO}}

---

## Example values (delete this section after customizing)

Illustrative only — replace placeholders above with your own numbers.

| Placeholder | Example |
|-------------|---------|
| `{{PORTFOLIO_PROFIT_TARGET}}` | $500,000 |
| `{{PATH_A_UNIT_SDE_PASS}}` | $150,000+ |
| `{{PATH_C_ALLIN_PASS}}` | $200,000–$600,000 |
| `{{PATH_C_EQUITY_PASS}}` | $80,000–$120,000 |
| `{{SCORE_PURSUE_MIN}}` | 70 |
