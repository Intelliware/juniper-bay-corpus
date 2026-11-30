---
title: "Equipment Lease Payment and Residual: Parameter Schedule"
id: equipment-lease-calculation-parameters
division: commercial
classification: confidential:commercial
doc_type: parameter-schedule
owner: "Head of Equipment Finance and Leasing"
version: "1.6"
effective: 2026-03-16
review: 2026-09-16
summary: "Current residual curves, maximum terms and early buyout premium for equipment leases, with the residual ceiling and yield floor they operate under."
systems: [leaseway]
products: [equipment-finance]
policies: [wholesale-credit-policy]
refers_to: [equipment-lease-calculation, equipment-finance-pricing-and-parameters]
related: [equipment-finance-operating-guide, commercial-credit-forum-minutes-2026-05, commercial-quarterly-review-fy2026-q3]
---

# Equipment Lease Payment and Residual: Parameter Schedule

## Purpose and status

This schedule holds the calibrated parameters for *Equipment Lease Payment and Residual*. Two limits come from *Equipment Finance and Leasing: Pricing and Risk Parameters* and are repeated here so that the curves can be read against them: residual values are capped at 22% of equipment cost, and new transactions carry a yield floor of 5.35%. No curve value may exceed the cap. Leaseway holds a copy of every curve; the Head of Equipment Finance and Leasing confirms the match after each change.

## Residual curves (percentage of equipment cost at lease end)

| Asset class | 36 months | 60 months | 84 months | Maximum term |
|---|---|---|---|---|
| Heavy trucks and trailers | 21.75% | 15.75% | 9.75% | 84 months |
| Construction and earth-moving | 20.25% | 14.75% | 8.25% | 84 months |
| Agricultural equipment | 19.25% | 13.25% | 7.75% | 96 months |
| Light trucks and vans | 18.75% | 11.75% | not offered | 72 months |
| Manufacturing and CNC machinery | 16.75% | 11.25% | 6.25% | 96 months |
| Medical and laboratory equipment | 12.25% | 7.25% | 3.75% | 84 months |
| Information technology and office technology | 5.75% | not offered | not offered | 48 months |

Terms between the columns interpolate in a straight line. Effective 2026-03-16; approved by the Chief Commercial Credit Officer on the recommendation of the Commercial Credit Forum. The previous curves were higher by between 0.5 and 1.5 percentage points on terms of 60 months or more (construction at 60 months was 16.25%, light trucks at 60 months was 13.25%), and the maximum term for information technology was 60 months. The reasons are remarketing results below the old curves on two asset classes and softer used-truck prices.

## Other parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Early buyout premium | 2.25% of net investment | 2026-03-16 | 1.5% | Head of Lending Products | Compensates for lost yield and funding break costs |
| Residual ceiling | 22% of equipment cost | 2025-09-01 | 25% | Chief Commercial Credit Officer | Set in the product parameters |
| Yield floor | 5.35% | 2025-09-01 | 5.10% | Head of Lending Products with Corporate Treasury | Set in the product parameters |

## Review triggers

The schedule is reviewed every six months. It is reviewed sooner if the average gain or loss on remarketed equipment in any asset class differs from the residual by more than 4 percentage points of cost over two quarters, if used-equipment indices fall sharply, or if Finance reports a residual impairment charge.

## Worked example with current values

A heavy truck costs CAD 420,000 and is leased for 60 months at 6.05%. The residual curve gives 15.75% at 60 months, or CAD 66,150, which is below the 22% cap of CAD 92,400.

- Monthly rate j = 0.504167%. Payment in advance = (420,000 − 66,150 ÷ 1.00504167^60) ÷ annuity-due factor = CAD 7,146.62.
- The implicit rate is 6.05%, above the 5.35% yield floor.
- After 30 payments the net investment is CAD 256,396. The early buyout premium of 2.25% is CAD 5,769, so the buyout amount is CAD 262,165.

## Governance

Changes are proposed by the Head of Equipment Finance and Leasing, reviewed by the Commercial Credit Forum and approved as shown. Staff must not share residual curves with vendors or clients.
