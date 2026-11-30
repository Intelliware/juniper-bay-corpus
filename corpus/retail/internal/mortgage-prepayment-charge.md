---
title: "Mortgage Prepayment Charge Calculation"
id: mortgage-prepayment-charge
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Mortgages and Home Equity"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay calculates the prepayment charge on closed mortgages: three months' interest, the interest rate differential on the discounted method, comparison-rate selection and the netting of prepayment privileges."
systems: [mooring-servicing]
products: [fixed-mortgage, variable-mortgage]
policies: [residential-mortgage-underwriting]
refers_to: [mortgage-prepayment-charge-parameters, mortgage-payment-calculation]
related: [sop-mortgage-prepayment-quote-and-discharge, fixed-mortgage-operating-guide, rates-and-fees-mortgages, fixed-mortgage-pricing-and-parameters, variable-mortgage-operating-guide]
---

# Mortgage Prepayment Charge Calculation

## Purpose and scope

This methodology defines the charge Juniper Bay applies when a client prepays a closed mortgage beyond the free prepayment privileges, or pays it out before maturity. It applies to the Fixed-Rate Mortgage and the Variable-Rate Mortgage and to the mortgage component of the Juniper Home Equity Line. Mooring Servicing calculates it for quotes, statements and payouts. Servicing staff, mortgage specialists and the disclosure team rely on it, and the same method drives the calculator and the annual statement.

## Formula

```text
Step 1  Prepaid amount subject to charge   B = Amount prepaid − unused annual lump-sum privilege
Step 2  Three months' interest             3MI = B × c × 3 / 12
Step 3  Original discount                  D = Posted(original term, at origination) − c
Step 4  Comparison rate                    comp = Posted(comparison term, today) − D
Step 5  Interest rate differential         IRD = B × (c − comp) × t_rem        (zero if c ≤ comp)
Step 6  Fixed-rate charge                  Charge = max(3MI, IRD)
Step 7  Variable-rate charge               Charge = 3MI at the current contract rate
```

This is the discounted method: the client's original discount from the posted rate is carried into the comparison rate, so a client does not lose the discount they negotiated.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| c | Client's contract rate | decimal | Mooring Servicing |
| B | Prepaid amount in excess of free privileges | CAD | Mooring Servicing |
| Posted(term, date) | Bank posted rate for a term on a date | decimal | rate table in Mooring Servicing |
| D | Discount from the posted rate at origination | decimal | stored on the loan at funding |
| comp | Comparison rate | decimal | calculated |
| t_rem | Remaining term in years | years | calculated |

## Conventions

- **Privileges first.** Free prepayment privileges are applied before any charge. Lump sums already prepaid in the contract year reduce the unused privilege, and a payment increase is not a prepayment.
- **Comparison term.** The remaining term is rounded down to the nearest posted term. A mortgage with 30 months left uses the 2-year posted rate; one with 11 months left uses the 1-year rate. The bank discloses this rule in the mortgage agreement and the online calculator.
- **Remaining term.** t_rem is the number of whole months remaining to maturity, counting a part month as a full month, divided by 12.
- **Rounding.** Charges are rounded to the cent, half up. Rates are not rounded.
- **Negative differential.** If the comparison rate is above the contract rate the IRD is zero and the charge is 3MI.
- **Terms over five years.** After five years on a mortgage with a term longer than five years, a borrower who is an individual may prepay on payment of three months' interest. Mooring Servicing applies Step 7 from that date.
- **Quotes.** A quote is calculated with the posted rates on the quote date and is valid for a limited period. A payout after the period is recalculated.
- **Fees.** Discharge and registration fees are separate from the prepayment charge and are not part of this calculation.

## Worked example

Illustrative values, not current parameters. A client with a five-year Fixed-Rate Mortgage originated for 420,000 dollars at a contract rate of 5.40%, when the five-year posted rate was 6.70%, pays out a balance of 300,000 dollars with 30 months to go. Today the 2-year posted rate is 5.20%.

1. Unused privilege: 15% × 420,000 = 63,000, so B = 300,000 − 63,000 = 237,000.
2. 3MI = 237,000 × 5.40% × 3 / 12 = 3,199.50.
3. D = 6.70% − 5.40% = 1.30 points.
4. comp = 5.20% − 1.30% = 3.90%.
5. IRD = 237,000 × (5.40% − 3.90%) × 2.5 = 8,887.50.
6. Charge = max(3,199.50; 8,887.50) = 8,887.50.

Without the privilege the IRD would have been 11,250.00 on the whole 300,000. For a Variable-Rate Mortgage with 200,000 dollars prepaid at a rate of 5.50%, the charge is 200,000 × 5.50% × 3 / 12 = 2,750.00.

## Parameters

The calibrated parameters are named here and valued in the *Mortgage Prepayment Charge Calculation: Parameter Schedule*:

- annual lump-sum prepayment privilege;
- payment increase privilege;
- quote validity period;
- waiver authority by role and amount.

The posted rates used in Steps 3 and 4 are in the rate grid in the *Fixed-Rate Mortgage Payment Calculation: Parameter Schedule*.

## Controls and governance

The Head of Mortgages and Home Equity owns the method and the Retail Pricing Committee approves any change to the comparison-term rule or to waiver authority. Each release of Mooring Servicing is tested against a reference pack of 60 payout cases that cover each term, privileges used and unused, and the terms-over-five-years rule. Servicing staff may not edit a quote; a waiver is recorded as a separate adjustment with the approver's role. Retail Credit Risk Strategy reports waived charges quarterly to the Retail Pricing Committee, and the Complaint Handling Policy applies to any dispute about a charge.

## Regulatory basis

The *Financial Consumer Protection Framework Regulations* require the agreement to disclose any prepayment charge and how it is calculated. The Code of Conduct for Federally Regulated Financial Institutions on mortgage prepayment information expects an explanation of how the comparison rate is set, a calculator and an estimate by phone. The Financial Consumer Agency of Canada's guidance expects the posted rate and discount to be disclosed and estimates to be flagged as estimates. Section 10 of the *Interest Act* limits the charge after five years on terms over five years.

## Related documents

*Prepayment Charge Quote, Payout and Discharge*, *Fixed-Rate Mortgage: Staff Operating Guide*, *Mortgage Rates and Prepayment Options*, *Fixed-Rate Mortgage: Pricing and Risk Parameters*.
