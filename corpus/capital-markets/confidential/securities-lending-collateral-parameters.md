---
title: "Securities Lending Fees and Collateral Haircuts: Parameter Schedule"
id: securities-lending-collateral-parameters
division: capital-markets
classification: confidential:capital-markets
doc_type: parameter-schedule
owner: "Head of Prime Services and Securities Lending"
version: "1.4"
effective: 2026-02-16
review: 2027-02-16
summary: "Current margin percentages, collateral haircuts, transfer thresholds and fee splits for securities lending, with a worked example."
systems: [collateral-mgmt, custody-hub]
refers_to: [securities-lending-collateral, prime-brokerage-pricing-and-parameters]
related: [prime-brokerage-operating-guide, trading-limits-policy-limits-schedule, collateral-optimization-charter, capital-markets-prime-services-and-securities-lending-procedure]
supersedes: [securities-lending-collateral-parameters-v1]
---

# Securities Lending Fees and Collateral Haircuts: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind *Securities Lending Fees and Collateral Haircuts*. Borrower exposure limits and the hard-to-borrow threshold stay in the *Prime Services: Pricing and Risk Parameters*, and are not repeated here.

## Margin percentages

| Situation | Margin on loan value | Effective | Previous value |
|---|---|---|---|
| Cash or Level 1 sovereign collateral, same currency as the loan | 102% | 2026-02-16 | 102% |
| All other collateral, or any loan collateralized in a different currency | 105% | 2026-02-16 | 104% |

Wholesale Credit Risk approved the increase from 104% because cross-currency loans moved more with the exchange rate than the old margin allowed.

## Haircut schedule

The haircut is applied to the market value of non-cash collateral before it counts against the requirement.

| Collateral type | Haircut | Effective | Previous value | Approved by |
|---|---|---|---|---|
| Cash | 0% | 2026-02-16 | 0% | Wholesale Credit Risk |
| Government of Canada and other Level 1 sovereign bonds | 1.5% | 2026-02-16 | 1.5% | Wholesale Credit Risk |
| Provincial bonds | 3.75% | 2026-02-16 | 3.25% | Wholesale Credit Risk |
| Investment-grade corporate bonds | 7.5% | 2026-02-16 | 7.0% | Wholesale Credit Risk |
| Large-capitalization listed equities | 11.5% | 2026-02-16 | 10.0% | Wholesale Credit Risk |
| Other listed equities | 16% | 2026-02-16 | 15% | Wholesale Credit Risk |

Rationale: the February 2026 recalibration used a two-year window that included the volatility of provincial spreads and equity drawdowns in the spring of 2025. Collateral outside this list has a haircut of 100%.

## Operating parameters

| Parameter | Current value | Effective | Previous value | Approved by |
|---|---|---|---|---|
| Minimum transfer amount | CAD 275,000 | 2026-02-16 | CAD 250,000 | Head of Prime Services and Securities Lending |
| Transfer increment | CAD 10,000 | 2026-02-16 | CAD 10,000 | Head of Prime Services and Securities Lending |
| Margin call cut-off for same-day settlement | 11:30 ET | 2026-02-16 | 12:00 ET | Head of Prime Services and Securities Lending |
| Client split of lending fee, custody clients | 77.5% | 2026-02-16 | 75% | Head of Prime Services and Securities Lending, with Custody Hub |
| Bank share of net cash reinvestment revenue | 30.5% | 2026-02-16 | 30.5% | Head of Prime Services and Securities Lending |
| Maximum share of one borrower's collateral in a single corporate issuer | 22.5% | 2026-02-16 | 25% | Wholesale Credit Risk |

## Review triggers

Haircuts are reviewed early if the price of a collateral class falls more than 9 percent in a month, if the rating agencies downgrade a provincial issuer in the eligible list, or if a borrower's collateral substitution rate rises above 8 percent of its loans in a quarter. A change in the haircut table needs Wholesale Credit Risk approval and is noted by the Capital Markets Risk Committee. The client split is reviewed with each custody client at contract renewal.

## Worked example with current values

A custody client lends CAD 24,000,000 of large-capitalization equities. The borrower posts provincial bonds.

- Margin is 105% (collateral other than cash or Level 1 sovereign bonds) and the haircut is 3.75%. Required collateral = 24,000,000 × 1.05 / (1 − 0.0375) = CAD 26,181,818.18.
- The next day the equities rise 4.2%, so the loan is worth CAD 25,008,000 and the requirement is CAD 27,281,454.55. The shortfall is CAD 1,099,636.36. It exceeds the minimum transfer amount of CAD 275,000, so Margin Call issues a call rounded up to the CAD 10,000 increment, which is CAD 1,100,000, before 11:30 ET.
- The loan earns a negotiated fee of 62 basis points for 30 days: 24,000,000 × 0.0062 × 30 / 365 = CAD 12,230.14. The client receives 77.5%, which is CAD 9,478.36, and the bank keeps CAD 2,751.78.
