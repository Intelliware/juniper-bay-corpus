---
title: "Asset-Based Lending Borrowing Base: Parameter Schedule"
id: abl-borrowing-base-parameters
division: commercial
classification: confidential:commercial
doc_type: parameter-schedule
owner: "Head of Commercial Banking (mid-market)"
version: "1.8"
effective: 2026-02-09
review: 2026-08-09
summary: "Current advance rates, aging and cross-aging limits, concentration cap, reserves and field exam frequency for asset-based lending."
systems: [fathom, sextant]
products: [operating-line]
policies: [wholesale-credit-policy]
refers_to: [abl-borrowing-base]
related: [operating-line-pricing-and-parameters, sop-abl-borrowing-base-monitoring, commercial-credit-forum-minutes-2026-01]
---

# Asset-Based Lending Borrowing Base: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values for *Asset-Based Lending Borrowing Base*. The advance rate on eligible receivables and inventory and the aging limit are the same values that apply to the Operating Line of Credit, so they are shown here for convenience and are owned in *Operating Line of Credit: Pricing and Risk Parameters*. Fathom and Sextant carry copies; the collateral analysis lead confirms they match after every change.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Advance rate, eligible receivables | 77.5% of eligible receivables | 2025-06-02 | 80% | Chief Commercial Credit Officer | Dilution rose across the mid-market book |
| Advance rate, eligible inventory (cost basis) | 42.5% of eligible inventory | 2025-06-02 | 45% | Chief Commercial Credit Officer | Recovery experience on workout files |
| Receivables ineligible after | 97 days from invoice date | 2025-06-02 | 90 days | Chief Commercial Credit Officer | Aligns with typical 60-day terms plus a payment grace |
| Inventory share of total availability | capped at 40% of total availability | 2025-06-02 | 50% | Chief Commercial Credit Officer | Limits reliance on the weaker collateral |
| Cross-aging percentage | 47.5% aged | 2026-02-09 | 50% | Commercial Credit Forum | Catches deteriorating debtors earlier |
| Concentration cap, single debtor | 22.5% of eligible receivables | 2026-02-09 | 25% | Commercial Credit Forum | Reduces single-name risk |
| Advance rate, insured foreign receivables | 72.5% | 2026-02-09 | 70% | Commercial Credit Forum | Insured balances recover reliably |
| Advance rate, inventory on appraised value | 82.5% of NOLV | 2026-02-09 | 80% | Commercial Credit Forum | Used where lower than the cost-basis result |
| Rent reserve | 2.5 months of rent | 2026-02-09 | 3 months | Commercial Credit Forum | Matches the usual landlord claim period |
| Borrowing base certificate | weekly when excess availability is below 13.5% of the facility limit; monthly otherwise | 2026-02-09 | 10% trigger | Commercial Credit Forum | Earlier warning of liquidity pressure |
| Field examination, standard | every 10 months | 2026-02-09 | every 12 months | Commercial Credit Forum | Examiner capacity and risk-based scheduling |
| Field examination, rating 7 to 8 | every 5 months | 2026-02-09 | every 6 months | Commercial Credit Forum | Closer monitoring of weaker credits |

## Review triggers

The schedule is reviewed every six months. An earlier review follows a field exam that finds dilution above the level assumed in the advance rate, two over-advances in a quarter, a change in insolvency priority law, or a request from the Senior Credit Committee after a sector review.

## Worked example with current values

A borrower has a CAD 6,000,000 facility, loans of CAD 1,900,000 and letters of credit of CAD 150,000.

- Gross receivables are CAD 3,460,000. Ineligible: past 97 days 260,000; cross-aged 120,000 (a debtor owing 300,000 with 180,000 aged is 60% aged, above 47.5%); contra 40,000; uninsured foreign 85,000. Eligible before the concentration test is CAD 2,955,000.
- The concentration cap is 22.5% of that, or CAD 664,875. The largest debtor's eligible balance is CAD 780,000, so CAD 115,125 is excess. Eligible receivables are CAD 2,839,875, of which CAD 150,000 is insured foreign.
- Receivable availability: domestic 2,689,875 × 77.5% = 2,084,653, plus insured foreign 150,000 × 72.5% = 108,750, giving 2,193,403.
- Eligible inventory is CAD 2,400,000 with NOLV at 66% of cost (1,584,000). Cost basis: 42.5% × 2,400,000 = 1,020,000. Appraisal basis: 82.5% × 1,584,000 = 1,306,800. The lesser is 1,020,000, which is inside the 40% cap (1,462,269).
- Reserves: source deductions 84,000, GST/HST 52,000, wages 36 × 2,000 = 72,000, rent 2.5 × 31,000 = 77,500. Total 285,500.
- Borrowing base = 2,193,403 + 1,020,000 − 285,500 = 2,927,903. Availability = 2,927,903 − 2,050,000 = 877,903, rounded down to 877,900.
- With 95,000 of payables more than 60 days past due, excess availability is 782,900, which is 13.05% of the limit and below the 13.5% trigger. Certificates become weekly.

## Governance

Changes are proposed by the Head of Commercial Banking (mid-market), reviewed by the Commercial Credit Forum and approved as shown. Staff must not disclose these parameters to clients or other institutions.
