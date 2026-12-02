---
title: "Securities Lending Fees and Collateral Haircuts: Parameter Schedule (superseded)"
id: securities-lending-collateral-parameters-v1
division: capital-markets
classification: confidential:capital-markets
doc_type: parameter-schedule
owner: "Head of Prime Services and Securities Lending"
version: "1.3"
effective: 2025-08-18
review: 2026-02-16
summary: "Superseded version of the Securities Lending Fees and Collateral Haircuts: Parameter Schedule, in force from 2025-08-18 until 2026-02-16."
systems: [collateral-mgmt, custody-hub]
refers_to: [securities-lending-collateral-parameters, securities-lending-collateral, prime-brokerage-pricing-and-parameters]
related: [securities-lending-collateral-parameters, prime-brokerage-operating-guide, trading-limits-policy-limits-schedule, collateral-optimization-charter]
superseded_by: securities-lending-collateral-parameters
---

# Securities Lending Fees and Collateral Haircuts: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-08-18 until 2026-02-16. It was replaced by the *Securities Lending Fees and Collateral Haircuts: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-02-16. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the calibrated values behind *Securities Lending Fees and Collateral Haircuts*. Borrower exposure limits and the hard-to-borrow threshold stay in the *Prime Services: Pricing and Risk Parameters*, and are not repeated here.

## Margin percentages

| Situation | Margin on loan value | Effective |
|---|---|---|
| Cash or Level 1 sovereign collateral, same currency as the loan | 102% | 2025-08-18 |
| All other collateral, or any loan collateralized in a different currency | 104% | 2025-08-18 |

Wholesale Credit Risk approved the increase from 104% because cross-currency loans moved more with the exchange rate than the old margin allowed.

## Haircut schedule

The haircut is applied to the market value of non-cash collateral before it counts against the requirement.

| Collateral type | Haircut | Effective | Approved by |
|---|---|---|---|
| Cash | 0% | 2025-08-18 | Wholesale Credit Risk |
| Government of Canada and other Level 1 sovereign bonds | 1.5% | 2025-08-18 | Wholesale Credit Risk |
| Provincial bonds | 3.25% | 2025-08-18 | Wholesale Credit Risk |
| Investment-grade corporate bonds | 7.0% | 2025-08-18 | Wholesale Credit Risk |
| Large-capitalization listed equities | 10.0% | 2025-08-18 | Wholesale Credit Risk |
| Other listed equities | 15% | 2025-08-18 | Wholesale Credit Risk |


## Operating parameters

| Parameter | Value | Effective | Approved by |
|---|---|---|---|
| Minimum transfer amount | CAD 250,000 | 2025-08-18 | Head of Prime Services and Securities Lending |
| Transfer increment | CAD 10,000 | 2025-08-18 | Head of Prime Services and Securities Lending |
| Margin call cut-off for same-day settlement | 12:00 ET | 2025-08-18 | Head of Prime Services and Securities Lending |
| Client split of lending fee, custody clients | 75% | 2025-08-18 | Head of Prime Services and Securities Lending, with Custody Hub |
| Bank share of net cash reinvestment revenue | 30.5% | 2025-08-18 | Head of Prime Services and Securities Lending |
| Maximum share of one borrower's collateral in a single corporate issuer | 25% | 2025-08-18 | Wholesale Credit Risk |

## Review triggers

Haircuts are reviewed early if the price of a collateral class falls more than 9 percent in a month, if the rating agencies downgrade a provincial issuer in the eligible list, or if a borrower's collateral substitution rate rises above 8 percent of its loans in a quarter. A change in the haircut table needs Wholesale Credit Risk approval and is noted by the Capital Markets Risk Committee. The client split is reviewed with each custody client at contract renewal.
