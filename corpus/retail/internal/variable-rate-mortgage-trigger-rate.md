---
title: "Variable-Rate Mortgage Repricing and Trigger Rate"
id: variable-rate-mortgage-trigger-rate
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Mortgages and Home Equity"
version: "1.4"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay reprices variable-rate mortgages when prime changes, and how it measures the trigger rate, trigger point and negative amortization on fixed-payment mortgages."
systems: [mooring-servicing]
products: [variable-mortgage]
policies: [residential-mortgage-underwriting]
refers_to: [variable-rate-mortgage-trigger-rate-parameters, variable-mortgage-pricing-and-parameters]
related: [sop-prime-rate-change-processing, sop-trigger-rate-client-outreach, variable-mortgage-operating-guide, variable-mortgage-product-sheet, mortgage-payment-calculation]
---

# Variable-Rate Mortgage Repricing and Trigger Rate

## Purpose and scope

This methodology explains how Mooring Servicing reprices a variable-rate mortgage when the bank's prime rate changes and how the bank detects a mortgage whose payment no longer covers its interest. It covers the Variable-Rate Mortgage, which has a fixed payment and an amortization that moves with the rate, and the adjustable-payment setting that a mortgage may be placed in by a client option or by a payment reset. Servicing staff, Retail Credit Risk Strategy and the outreach team rely on the results.

## Formula

Interest accrues daily and posts monthly, with monthly compounding.

```text
Step 1  Contract rate               rate = Prime + spread          (spread is usually negative)
Step 2  Monthly rate                r = rate / 12
Step 3  Interest for the month      Interest = B × r
Step 4  Principal repaid            Principal = PMT − Interest     (negative if Interest > PMT)
Step 5  Remaining amortization      n_rem = −ln(1 − B × r / PMT) / ln(1 + r)     (only while B × r < PMT)
Step 6  Adjustable-payment repricing  PMT_new = B × r_new / (1 − (1 + r_new)^−n_rem_contract)
Step 7  Trigger rate                TR = PMT × 12 / B
Step 8  Semi-annual equivalent      TR_s = 2 × ((1 + PMT / B)^6 − 1)
Step 9  Trigger point               B ≥ TP% × original principal
Step 10 Negative amortization       B_next = B + (Interest − PMT)   when rate > TR
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Prime | Juniper Bay Bank prime rate | decimal | Treasury, loaded to Mooring Servicing |
| spread | Contractual spread to prime, fixed for the term | decimal | Mooring Servicing |
| B | Outstanding principal at the start of the month | CAD | Mooring Servicing |
| PMT | Regular monthly payment | CAD | Mooring Servicing |
| n_rem | Remaining amortization in months at the current rate | months | calculated |
| n_rem_contract | Remaining months on the original amortization schedule | months | Mooring Servicing |
| TR | Trigger rate: the contract rate at which payment equals interest | decimal | calculated |
| TP% | Trigger point percentage of original principal | percent | parameter |

## Conventions

- **Timing.** A prime change takes effect on the business day the bank announces. Interest before that day accrues at the old rate and interest from that day at the new rate, so a mortgage can have two rates in one statement month.
- **Rounding.** Carry full precision; post interest to the cent, half up. Show rates to two decimals.
- **Trigger rate basis.** Trigger rate is expressed as a nominal rate compounded monthly, the basis on which interest is posted. For comparison with the semi-annual rates on fixed mortgages, Step 8 gives the semi-annual equivalent, which is slightly higher.
- **Infinite amortization.** When Interest is equal to or above PMT, Step 5 has no solution. Mooring Servicing records the amortization as "not repaid at this rate" and starts the trigger workflow rather than showing a number.
- **Payment resets.** When a payment reset or conversion fires, the payment is recalculated with Step 6 over the original remaining schedule and the client is notified in advance. A reset is not a default and needs no credit decision.
- **Disclosure.** The client sees how the rate is set, how the payment changes and what happens when interest exceeds the payment, as the consumer protection framework requires.

## Worked example

Illustrative values, not current parameters. A fixed-payment mortgage has a balance of 480,000 dollars, a monthly payment of 2,800 dollars and a contract rate of prime minus 0.50 points.

| Prime | Contract rate | Interest | Principal repaid | Remaining amortization |
|---|---|---|---|---|
| 6.00% | 5.50% | 2,200.00 | 600.00 | 336.9 months (28.1 years) |
| 6.50% | 6.00% | 2,400.00 | 400.00 | 390.2 months (32.5 years) |
| 7.00% | 6.50% | 2,600.00 | 200.00 | 488.5 months (40.7 years) |

The trigger rate is 2,800 × 12 / 480,000 = 7.00%, and its semi-annual equivalent is 7.1029%. If prime reaches 7.90%, the contract rate is 7.40% and interest is 2,960.00, so each payment leaves 160.00 of interest unpaid. After 12 such payments the balance has grown to 481,986.48.

For an adjustable-payment mortgage with the same 480,000 balance and 276 months remaining, a contract rate of 5.50% gives a payment of 3,068.58. If prime rises 0.80 points, the new rate is 6.30% and the payment becomes 3,297.12.

## Parameters

The calibrated parameters are named here and valued in the *Variable-Rate Mortgage Repricing and Trigger Rate: Parameter Schedule*:

- prime-minus spread by client segment;
- trigger point percentage;
- early-warning amortization threshold for outreach;
- payment-increase threshold for advisor contact on a reset;
- outreach timing after a trigger rate is reached.

The payment-reset trigger on remaining amortization is also in *Variable-Rate Mortgage: Pricing and Risk Parameters*.

## Controls and governance

The Head of Mortgages and Home Equity owns the method; the Chief Retail Credit Officer approves changes to the reset and outreach thresholds. On every prime change Mooring Servicing produces a repricing report, and a second analyst agrees the new-rate count and a sample of recalculated payments before the change is released, as set out in *Prime Rate Change Processing*. Retail Credit Risk Strategy monitors the number of mortgages near their trigger rate and reports it monthly, and the prime-rate shock in the enterprise stress test uses these formulas. The daily trigger test is run by servicing and described in *Trigger Rate Monitoring and Client Outreach*.

## Regulatory basis

The *Financial Consumer Protection Framework Regulations* require disclosure of how a variable rate is set and what happens when a rate change exceeds the payment. The Financial Consumer Agency of Canada expects lenders to reach out early to clients on fixed-payment variable mortgages, and its guidance on existing mortgages in exceptional circumstances expects relief such as temporary amortization extensions. OSFI has said publicly that it watches fixed-payment variable mortgages with negative amortization for capital and risk-management purposes.

## Related documents

*Prime Rate Change Processing*, *Trigger Rate Monitoring and Client Outreach*, *Variable-Rate Mortgage: Staff Operating Guide*, *Fixed-Rate Mortgage Payment Calculation*.
