---
title: "Hedge Accounting Effectiveness Testing: Parameter Schedule"
id: hedge-effectiveness-testing-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Asset-Liability Management"
version: "1.6"
effective: 2026-01-12
review: 2027-01-12
summary: "Current internal effectiveness bands, rebalancing triggers, ineffectiveness reporting level and macro hedge designation cap, with a worked example."
systems: [keystone-alm, anchor]
policies: [accounting-policy-manual]
refers_to: [hedge-effectiveness-testing, irrbb-policy-limits-schedule]
related: [accounting-policy-manual, irrbb-policy, alco-minutes-2026-05, treasury-quarterly-review-fy2026-q3]
---

# Hedge Accounting Effectiveness Testing: Parameter Schedule

## Purpose

This schedule holds the internal values used with the *Hedge Accounting Effectiveness Testing* methodology. The 80% to 125% dollar-offset corridor, the regression requirements and the standards for designation are set by accounting standards and are described in the methodology and the *Accounting Policy Manual*. The values here are Juniper Bay's own early-warning bands and triggers, which are tighter than the corridor so that a hedge is corrected before it fails.

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Internal dollar-offset band, retrospective and prospective | 90.5% to 110.5% | 2026-01-12 | 88% to 113% | Head of Asset-Liability Management | Early warning well inside the 80% to 125% corridor |
| Internal regression R-squared threshold | At least 0.92 | 2026-01-12 | 0.90 | Head of Asset-Liability Management | Higher than the 0.80 accounting threshold |
| Consecutive quarterly tests outside the internal band that trigger rebalancing or re-designation | 2 | 2026-01-12 | 3 | Head of Asset-Liability Management | Faster correction after the 2025 volatility in basis spreads |
| Ineffectiveness reported to ALCO, per portfolio per quarter | CAD 3.45 million | 2026-01-12 | CAD 4.0 million | ALCO | Keeps profit and loss volatility visible |
| Maximum share of a macro hedge bucket that may be designated | 88.5% of the expected remaining balance | 2026-01-12 | 90% | Chief Financial Officer | Leaves room for prepayment and withdrawal behaviour above the model |
| Hedge documentation completed no later than | 1 business day after trade date | 2026-01-12 | 2 business days | Chief Financial Officer | Designation must precede the first test |

## What happens when a trigger is reached

- A test outside the internal band is recorded in Keystone and reported to the Head of Asset-Liability Management. It does not on its own end hedge accounting.
- A second consecutive test outside the band triggers a rebalancing review: Asset-Liability Management proposes a change to the hedge ratio or a re-designation, and Accounting Policy concurs. Authority to change a designation is held by the Chief Financial Officer and is described in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*.
- A test outside the 80% to 125% corridor, or a regression R-squared below 0.80, ends hedge accounting from the last passing date.
- Ineffectiveness above the reporting level goes to the next ALCO meeting with its cause.

## Review triggers

The schedule is reviewed at least annually, and sooner if two or more hedges breach the internal band in the same quarter, if the accounting standard applied to hedge accounting changes, or if basis spreads between the hedged item and the swap curve move by more than 15 basis points in a quarter. Accounting Policy concurs with every change.

## Worked example with current values

Test results for a quarter on one fair value hedge.

- The methodology's illustrative hedge has a dollar offset of 100.9% and an R-squared of 0.990. Both are inside the internal band of 90.5% to 110.5% and above the 0.92 threshold, so the hedge passes with no action.
- A second hedge has a cumulative change of −2,350 on the hedged item and +2,640 on the swap, in CAD thousands. The dollar offset is 2,640 / 2,350 = 112.3%. That is inside the accounting corridor of 80% to 125% but above the internal band of 110.5%. It is the first quarterly test outside the band, so it is recorded and reported; if the next quarter's test is also outside the band, a rebalancing review follows.
- The ineffectiveness of this second hedge is 2,640 − 2,350 = CAD 290 thousand, which is below the ALCO reporting level of CAD 3.45 million for the portfolio.
