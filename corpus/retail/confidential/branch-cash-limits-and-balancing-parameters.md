---
title: "Branch Cash Limits and Teller Balancing: Parameter Schedule"
id: branch-cash-limits-and-balancing-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Branch Network"
version: "1.7"
effective: 2026-09-01
review: 2027-03-01
summary: "Current vault and teller cash limits by branch tier, insurance limits, variance tolerances and replenishment buffers."
systems: [teller-one, vaultline]
refers_to: [branch-cash-limits-and-balancing]
related: [sop-teller-balancing, sop-atm-cash-replenishment, branch-of-the-future-status-report, retail-branch-network-overview]
---

# Branch Cash Limits and Teller Balancing: Parameter Schedule

This schedule holds the current calibrated values for the *Branch Cash Limits and Teller Balancing* methodology. Branches are placed in tiers by transaction volume: tier 1 for flagship branches, tier 2 for standard branches and tier 3 for small and community branches. Security controls over cash are in the *Physical Security Standard*. All figures are fictional and illustrative.

## Cash limits by branch tier

| Tier | Vault limit at close | Teller drawer limit | Effective | Previous vault and drawer limits |
|---|---|---|---|---|
| 1 | CAD 515,000 | CAD 28,500 | 2026-09-01 | CAD 540,000 and CAD 30,000 |
| 2 | CAD 345,000 | CAD 21,000 | 2026-09-01 | CAD 360,000 and CAD 22,000 |
| 3 | CAD 205,000 | CAD 14,250 | 2026-09-01 | CAD 215,000 and CAD 15,000 |

The limits were lowered after Corporate Insurance reduced the insured limit on premises at the 2026 renewal. Changes are approved by the Head of Branch Network and the Chief Operating Officer.

## Insurance and replenishment parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Insured limit on premises, per branch | CAD 1,160,000 | 2026-07-01 | CAD 1,300,000 | Corporate Insurance | Set at the insurance renewal |
| Utilization cap for planning | 80% of the insured limit | 2026-07-01 | 85% | Head of Branch Network | Headroom for unplanned deposits |
| ATM and recycler safety factor | 1.18 | 2026-09-01 | 1.25 | Head of Branch Network | Fewer stock-outs than planned since 2025 |
| ATM and recycler minimum reserve | CAD 16,000 | 2026-09-01 | CAD 20,000 | Head of Branch Network | Cost of holding cash |

## Variance tolerances

| Measure | Current value | Effective | Previous value | Approving body |
|---|---|---|---|---|
| Teller drawer daily variance tolerance | CAD 14 | 2026-03-02 | CAD 20 | Head of Branch Network |
| Immediate investigation threshold, any single variance | CAD 55 or more | 2026-03-02 | CAD 60 | Head of Branch Network |
| Repeat rule | 3 variances above the tolerance in 30 days by the same teller | 2026-03-02 | 4 in 30 days | Head of Branch Network |
| Vault variance tolerance | none; every variance is investigated | 2024-01-01 | none | Head of Branch Network |
| ATM and recycler reconciliation tolerance | CAD 40 per replenishment | 2026-03-02 | CAD 50 | Head of Branch Network |

## Review triggers

The Head of Branch Network reviews the schedule when:

- the insured limit or the insurance conditions change;
- ATM stock-outs exceed 0.8% of ATM-days in a month;
- more than 6% of teller days show a variance above the tolerance;
- a branch moves tier or converts to the Branch of the Future format.

## Worked example with current values

A tier 1 branch has 8 teller drawers and 140,000 dollars in recyclers and ATMs.

1. Planned cash = 515,000 + 8 × 28,500 + 140,000 = 883,000.
2. The planning ceiling is 80% × 1,160,000 = 928,000, so the test passes with 45,000 to spare. With 10 drawers, planned cash would be 515,000 + 285,000 + 140,000 = 940,000, above the ceiling, so the vault limit would have to fall by at least 12,000.

A tier 2 ATM has 71,000 dollars on hand. The order covers Thursday (payday, forecast 51,000 with an event index of 1.15), Friday 56,000 and Saturday 38,000. Total demand is 58,650 + 56,000 + 38,000 = 152,650. Multiplied by the safety factor of 1.18 it is 180,127. Adding the reserve of 16,000 and deducting 71,000 on hand gives 125,127, rounded up to 130,000.

For balancing, a teller whose drawer should hold 18,640.00 counts 18,626.50, a variance of −13.50. That is within the tolerance of 14 and is logged. A later variance of −57.25 is above 55 and is investigated at once. A teller with a third variance above 14 within 30 days is escalated under the repeat rule.
