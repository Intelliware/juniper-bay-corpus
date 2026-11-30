---
title: "Equipment Lease Payment and Residual"
id: equipment-lease-calculation
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Equipment Finance and Leasing"
version: "1.6"
effective: 2026-03-16
review: 2027-03-16
summary: "How Leaseway calculates a lease payment in advance with a residual, the implicit rate, the lessor's net investment and an early buyout amount."
systems: [leaseway]
products: [equipment-finance]
policies: [wholesale-credit-policy]
refers_to: [equipment-lease-calculation-parameters, equipment-finance-pricing-and-parameters]
related: [equipment-finance-operating-guide, sop-equipment-lease-booking, commercial-equipment-finance-and-leasing-procedure, equipment-finance-product-sheet]
---

# Equipment Lease Payment and Residual

## Purpose and scope

This methodology explains how Equipment Finance and Leasing prices a lease and measures the lessor's investment over its life. It covers finance leases and loans on new and used equipment booked in Leaseway, including vendor programme leases. Operating leases where Juniper Bay keeps the equipment on its own balance sheet are rare and follow Finance's direction. The account officer, the pricing analyst, Finance and Credit rely on the results.

## Formula

**Step 1. Payment in advance with a residual.** Payments fall at the start of each period.

```text
j = Annual nominal rate ÷ 12
Payment = ( Cost − Residual ÷ (1 + j)^n ) ÷ ( 1 + (1 − (1 + j)^−(n−1)) ÷ j )
```

The denominator is the annuity-due factor for n payments, with the first payment made at inception.

**Step 2. Implicit rate.** The implicit rate is the monthly rate j at which the present value of the payments plus the residual equals the cost, solved by iteration in Leaseway.

**Step 3. Net investment (IFRS 16 lessor, finance lease).**

```text
Net investment at time t = PV of remaining payments + PV of residual
                           (both at the implicit rate)
Finance income for a month = Net investment after the payment × j
```

**Step 4. Early buyout.**

```text
Buyout amount = Net investment at the payment date × (1 + Early buyout premium)
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Cost | Equipment cost financed, net of the client's down payment | CAD | Leaseway |
| Residual | Expected value at lease end, from the residual curve for the asset class and term | CAD | Leaseway, residual table |
| n | Number of monthly payments | months | Leaseway |
| Annual nominal rate | Lease rate quoted to the client | % | Leaseway pricing |
| Early buyout premium | Charge to compensate for lost yield | % | Leaseway parameter |

## Conventions

- Payments are monthly in advance; the first falls on the lease start date. A 30/360 convention is used for stub periods, and a stub shorter than 15 days is added to the first period's interest.
- The rate is a nominal annual rate compounded monthly. For comparison with loans, the effective annual rate is shown on the pricing sheet.
- Residual values are expressed as a percentage of equipment cost and may not exceed the ceiling in *Equipment Finance and Leasing: Pricing and Risk Parameters*.
- Initial direct costs are added to the net investment and amortized through the implicit rate; Finance books them.
- Amounts round to the cent; the last payment absorbs any rounding.
- HST or provincial sales tax on each payment is billed separately and is not part of the payment calculation.

## Lessor classification

Finance decides whether a lease is a finance lease under IFRS 16 on the lease's substance: whether it transfers substantially all the risks and rewards of ownership. The ratio of the present value of lease payments to the equipment's fair value, the share of the economic life the term covers, a purchase option and the specialised nature of the asset all feed the judgment. Leaseway reports the indicators, and Finance records the conclusion. Leases classified as operating leases are outside this method.

## Worked example

Illustrative values, not current parameters. A CAD 465,000 truck, 60 months, a residual of 15% (CAD 69,750) and a rate of 6.20%.

1. j = 0.062 ÷ 12 = 0.516667%. The annuity-due factor for 60 payments is 51.74 (1 + (1 − 1.00516667^−59) ÷ 0.00516667).
2. Present value of the residual = 69,750 ÷ 1.00516667^60 = 51,199.
3. Payment = (465,000 − 51,199) ÷ 51.74 = CAD 7,997.16.
4. Check: the present value of 60 payments is 413,801, and 413,801 + 51,199 equals the cost of 465,000; iteration returns an implicit rate of 6.20% a year.
5. The ratio of the present value of payments to cost is 89.0%.
6. After 24 payments, 36 payments remain and the next is due now. Net investment = 7,997.16 × (1 + (1 − 1.00516667^−35) ÷ 0.00516667) + 69,750 ÷ 1.00516667^36 = CAD 321,387.
7. With an assumed early buyout premium of 2.25%, the buyout is 321,387 × 1.0225 = CAD 328,618.

## Parameters

The calibrated parameters are the residual curves by asset class and term, the maximum residual, the maximum term by asset class, the early buyout premium and the minimum yield. Current values are in the *Equipment Lease Payment and Residual: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Equipment Finance and Leasing owns the method. Leaseway's calculator is tested against an independent spreadsheet each quarter and after every release. Residual curves are reviewed against remarketing results and used-equipment appraisals; Finance tests residuals for impairment each quarter. Booking follows *Equipment Lease Booking* (SOP).

## Regulatory basis

IFRS 16 (Leases) governs lessor classification and net investment measurement. Capital treatment follows OSFI's Capital Adequacy Requirements Guideline. Interest rate disclosure to borrowers follows the Bank Act and the Interest Act.

## Related documents

*Equipment Finance and Leasing: Staff Operating Guide*, *Lease Funding and Delivery Verification Procedure*, *Equipment Lease Booking* (SOP), *Equipment Finance and Leasing* (product sheet).
