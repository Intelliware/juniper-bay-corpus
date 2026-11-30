---
title: "Fixed-Rate Mortgage Payment Calculation"
id: mortgage-payment-calculation
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Mortgages and Home Equity"
version: "2.1"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay converts a semi-annually compounded contract rate into the payment for each payment frequency, and how it prices the stub period before the first regular payment."
systems: [bayline, mooring-servicing]
products: [fixed-mortgage]
policies: [residential-mortgage-underwriting]
refers_to: [mortgage-payment-calculation-parameters, fixed-mortgage-pricing-and-parameters]
related: [fixed-mortgage-operating-guide, sop-mortgage-rate-hold-and-commitment, sop-mortgage-renewal-and-switch, rates-and-fees-mortgages, mortgage-prepayment-charge]
---

# Fixed-Rate Mortgage Payment Calculation

## Purpose and scope

This methodology sets out how Juniper Bay calculates the regular payment on a closed Fixed-Rate Mortgage, and the interest charged between funding and the first regular payment period. It applies to every fixed-rate mortgage originated in Bayline and serviced in Mooring Servicing, including the mortgage component of the Juniper Home Equity Line. Mortgage specialists, underwriters, servicing staff and the disclosure team rely on it, and Bayline and Mooring Servicing must produce identical results.

Variable-rate mortgages are covered in *Variable-Rate Mortgage Repricing and Trigger Rate*. Prepayment charges are in *Mortgage Prepayment Charge Calculation*.

## Formula

The contract rate of a fixed-rate mortgage is a nominal annual rate compounded semi-annually, not in advance. The *Interest Act* requires this to be stated, and Juniper Bay discloses it that way in the commitment letter.

```text
Step 1  Rate per payment period     r = (1 + j2 / 2)^(2 / m) − 1
Step 2  Number of payments          n = amortization in years × m
Step 3  Regular payment             PMT = P × r / (1 − (1 + r)^−n)
Step 4  Accelerated bi-weekly       PMT_abw = PMT_monthly / 2, paid 26 times a year
Step 5  Accelerated weekly          PMT_aw = PMT_monthly / 4, paid 52 times a year
Step 6  Stub interest (IAD)         IAD = P × ((1 + j2 / 2)^(2 × d / 365) − 1)
Step 7  Effective annual rate       EAR = (1 + j2 / 2)^2 − 1
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| j2 | Contract rate, nominal annual, compounded semi-annually | decimal | Bayline commitment |
| m | Payments a year: 12, 24, 26 or 52 | count | Bayline |
| n | Payments over the amortization, not the term | count | Bayline |
| P | Principal advanced, including any capitalised default insurance premium | CAD | Bayline |
| r | Rate per payment period | decimal | calculated |
| d | Days from the funding date to the interest adjustment date | days | Mooring Servicing |
| IAD | Interest adjustment amount for the stub period | CAD | calculated |

The contract rate j2 is the special rate or the posted rate less any discretionary discount. The current grid, the rate-hold days and the maximum discretionary discount by channel are in the *Fixed-Rate Mortgage Payment Calculation: Parameter Schedule*. The margin floor is in *Fixed-Rate Mortgage: Pricing and Risk Parameters*.

## Conventions

- **Compounding.** Semi-annual, not in advance. The rate is never converted by dividing by 12; Step 1 always goes through the semi-annual factor.
- **Rounding.** Carry full precision through every step. Round the payment to the nearest cent, half up. Mooring Servicing adjusts the final payment so the balance reaches zero, which absorbs the rounding residue.
- **Accelerated payments.** Twenty-six half-monthly payments equal 13 monthly payments a year, so the amortization shortens. Mooring Servicing recalculates the end date from the rounded accelerated payment.
- **Stub period.** Interest from the funding date to the interest adjustment date is calculated per day on the compounding basis in Step 6 and collected at funding or added to the first payment, as the client chooses. It uses actual days over a 365-day year, including in leap years.
- **Amortization versus term.** The payment is calculated over the amortization, but the rate is fixed only for the term. At renewal the payment is recalculated on the remaining balance and remaining amortization.
- **Zero or negative values.** A rate of zero is rejected by Bayline, and a payment below the interest due in a period is a calculation defect and blocks funding.

## Worked example

Illustrative values, not current parameters. A client borrows 450,000 dollars at 4.80% compounded semi-annually over 25 years.

| Frequency | Rate per period | Payments | Payment |
|---|---|---|---|
| Monthly | 0.3960577% | 300 | 2,566.22 |
| Semi-monthly | 0.1978332% | 600 | 1,281.84 |
| Bi-weekly | 0.1826013% | 650 | 1,183.15 |
| Weekly | 0.0912590% | 1,300 | 591.31 |
| Accelerated bi-weekly | not applicable | about 561 | 1,283.11 |
| Accelerated weekly | not applicable | about 1,120 | 641.56 |

The effective annual rate is 4.8576%. In the first month, interest is 450,000 × 0.3960577% = 1,782.26 and 783.97 goes to principal. The accelerated bi-weekly payment of 1,283.11 pays the mortgage off in about 560.6 payments, or 21.6 years, instead of 25.

For a mortgage funded 18 days before the interest adjustment date, the stub interest is 450,000 × ((1.024)^(2 × 18 / 365) − 1) = 1,053.86.

## Parameters

The calibrated parameters are named here and valued in the *Fixed-Rate Mortgage Payment Calculation: Parameter Schedule*:

- posted rate by term;
- special rate by term;
- rate-hold days;
- maximum discretionary discount by channel.

## Controls and governance

The Head of Mortgages and Home Equity owns the method. A change to the formula or conventions needs approval from the Chief Retail Credit Officer and a parallel run in Bayline and Mooring Servicing before release. Each release of either system must reproduce the reference payments in the test pack to the cent. Finance reconciles interest income to the Mooring Servicing sub-ledger monthly, and a mortgage servicing interest adjustment error is treated as an operational risk event under the operational risk framework. Mortgage Operations samples funded files each month to confirm the disclosed payment equals the recalculated payment.

## Regulatory basis

The *Interest Act* requires a blended-payment mortgage on real property to state its rate yearly or half-yearly, not in advance. The *Bank Act* and the *Financial Consumer Protection Framework Regulations* require the commitment to disclose the rate, the payment and the cost of borrowing before the client is bound. OSFI Guideline B-20 expects payments to be calculated on the actual amortization, which the qualification method in *Mortgage Debt Service Ratios and Qualifying Rate* then tests.

## Related documents

*Fixed-Rate Mortgage: Staff Operating Guide*, *Mortgage Rate Hold, Commitment and Funding*, *Mortgage Renewal and Switch*, *Mortgage Rates and Prepayment Options*.
