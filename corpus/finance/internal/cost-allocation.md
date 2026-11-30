---
title: "Cost Allocation to Business Segments"
id: cost-allocation
division: finance
classification: internal
doc_type: calculation-methodology
owner: "Head of Management Reporting"
version: "3.1"
effective: 2026-11-01
review: 2027-11-01
summary: "How Juniper Bay allocates premises, human resources, technology and operations costs to business segments with activity drivers and a step-down order, and which corporate costs stay unallocated."
systems: [anchor, ledgerline]
refers_to: [cost-allocation-parameters, cloud-cost-chargeback]
related: [cost-allocation-parameters, segment-profitability, cloud-cost-chargeback, finance-financial-planning-and-analysis-overview, finance-operating-model]
---

# Cost Allocation to Business Segments

## Purpose and scope

This methodology explains how Management Reporting assigns the cost of shared support services to the business segments so that each segment's profit reflects the services it uses. It covers four service pools (premises, human resources, technology and operations), the activity drivers that measure use, the step-down order in which pools allocate to each other, and the corporate costs that are deliberately left unallocated. Management Reporting runs the allocation each month in Ledgerline after the sub-ledgers close. Segment heads rely on the results for their business reviews, and *Segment Profitability and Attributed Capital* uses them to calculate segment net income. Technology unit rates for cloud and infrastructure use are set under *Cloud and Infrastructure Cost Chargeback*.

## Formula

```text
Step 1  Driver rate = Pool cost (after receipts) / Total driver volume
Step 2  Allocation to a unit = Driver rate x Unit's driver volume
Step 3  Step-down: pools are processed in a fixed order. Each pool allocates its cost,
        including costs received from earlier pools, to later pools and to segments.
        Nothing is allocated back to an earlier pool.
Step 4  Segment total = Direct costs + SUM of allocations received from all pools
Step 5  Fully loaded cost of a segment = Segment total
        Direct-only cost of a segment     = Direct costs
Step 6  Recovery from a legal entity (shared-service charge)
        = Fully allocated cost of services provided x (1 + Recovery markup)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Pool cost | Operating cost of a service pool for the month, before allocation | CAD | Anchor cost centres |
| Driver volume | Measure of use: square feet occupied, headcount, support tickets or transactions processed | Units | Premises records, HR system, service desk, Current and Cardinal volumes |
| Driver rate | Cost per unit of driver | CAD per unit | Calculated in Ledgerline |
| Allocation order | Sequence of pools in the step-down | Rank | Parameter schedule |
| Recovery markup | Mark-up on cost charged to a legal entity for shared services | % | Parameter schedule |

## Conventions

- **Order of the step-down:** premises first, then human resources, then technology, then operations. Each pool is allocated after it has received its share of earlier pools, so a pool never receives cost from a later pool.
- **Drivers:** premises use square feet occupied, human resources use average headcount, technology uses support tickets (and the unit rates set under *Cloud and Infrastructure Cost Chargeback* for cloud use), and operations use transaction counts. A driver is frozen for the quarter at the average of the prior quarter's actual volumes.
- **Unallocated corporate costs:** costs of the Board, shareholder services, enterprise strategy and a share of the corporate functions that no segment drives stay in Corporate and Other. They are shown as unallocated in segment reports and are not spread by revenue.
- **Direct and fully loaded views:** both views are published. Product and client profitability uses the fully loaded view, and spending decisions use the direct view.
- **Timing and true-up:** the allocation runs at working day 3 of the close. Rates are set in advance for the year, and a true-up of actual to charged cost is booked in the last month of each quarter.
- **Rounding:** allocations are calculated to the cent and any remainder is added to Corporate and Other so that the total allocated always equals the pool cost.
- **Intercompany:** charges to Juniper Bay Payments Inc. and other legal entities use the cost-plus recovery in Step 6 and are eliminated on consolidation.

## Worked example

Illustrative values, not current parameters, in CAD millions for one month. Pools: premises 60.0, human resources 90.0, technology 240.0 and operations 180.0. The segments are Personal Banking, Business and Commercial Banking, Payments and Corporate and Other.

1. Premises allocates 60.0 by square feet: human resources 5% (3.00), technology 12% (7.20), operations 18% (10.80), Personal Banking 35% (21.00), Business and Commercial 17% (10.20), Payments 8% (4.80) and Corporate and Other 5% (3.00).
2. Human resources now holds 90.0 + 3.00 = 93.00 and allocates by headcount: technology 20% (18.60), operations 25% (23.25), Personal Banking 28% (26.04), Business and Commercial 14% (13.02), Payments 9% (8.37), Corporate and Other 4% (3.72).
3. Technology holds 240.0 + 7.20 + 18.60 = 265.80 and allocates by tickets: operations 10% (26.58), Personal Banking 45% (119.61), Business and Commercial 28% (74.42), Payments 14% (37.21), Corporate and Other 3% (7.97).
4. Operations holds 180.0 + 10.80 + 23.25 + 26.58 = 240.63. With 1,203.15 million transactions the driver rate is 240.63 / 1,203.15 = CAD 0.20 per transaction. Personal Banking (52% of volume) receives 125.13, Business and Commercial (30%) 72.19, Payments (15%) 36.09 and Corporate and Other (3%) 7.22.

Totals allocated: Personal Banking 291.78, Business and Commercial 169.83, Payments 86.48 and Corporate and Other 21.91, which sum to 570.00, equal to the four pool costs of 570.00. Amounts are shown to two decimals, so a listed step can differ from the sum of its parts by 0.01; the engine books the remainder to Corporate and Other.

## Parameters

The calibrated parameters are the FY2027 driver rates for each service, the allocation order, the share of corporate function cost that is allocated, and the recovery markup for legal entities. Current values are in the *Cost Allocation to Business Segments: Parameter Schedule*.

## Controls and governance

The Head of Management Reporting owns the method, and the Chief Financial Officer approves changes to drivers and order. Financial Planning and Analysis reviews the pools with each service owner before the year starts, and segment heads may challenge a driver through the allocation review, which meets in the first week of each quarter. Management Reporting reconciles total allocated cost to total pool cost every month, and Internal Audit tests the driver data each year. Changes during a year are applied from the next quarter and prior periods are restated only for the fully loaded comparison.

## Regulatory basis

Segment results must reflect how management reviews them under IFRS 8 Operating Segments. Charges to legal entities follow the transfer pricing rules in the Income Tax Act, and the cost-plus approach is documented in the tax file. Regulatory returns use legal-entity results, not allocated segment results.

## Related documents

*Segment Profitability and Attributed Capital*, *Cloud and Infrastructure Cost Chargeback*, *Finance Operating Model*, *Anchor System Overview*, *Ledgerline System Overview*.
