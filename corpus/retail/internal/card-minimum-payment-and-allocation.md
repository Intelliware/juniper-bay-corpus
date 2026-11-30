---
title: "Credit Card Minimum Payment and Payment Allocation"
id: card-minimum-payment-and-allocation
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Card Services"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay calculates the minimum card payment, allocates payments above the minimum to the highest-rate balances and estimates the time to repay shown on the statement."
systems: [cardinal]
policies: [retail-credit-policy]
products: [credit-card]
refers_to: [card-minimum-payment-and-allocation-parameters, credit-card-pricing-and-parameters]
related: [card-interest-and-grace-period, sop-card-statement-and-interest-review, credit-card-operating-guide, retail-card-services-procedure, sop-hardship-arrangements]
---

# Credit Card Minimum Payment and Payment Allocation

## Purpose and scope

This methodology defines how Cardinal calculates the minimum payment on each statement, how a payment is applied across the balances on an account, and how the statement estimates how long repayment would take if the cardholder pays only the minimum. It applies to every personal credit card. Card Services, statement operations, collections and the disclosure team rely on it, and the minimum payment feeds the delinquency measure in *Collections Roll Rates and Treatment Strategy*.

## Formula

```text
Step 1  Formula minimum         M0 = Interest + Fees + p × StatementBalance
Step 2  Floor                   M1 = max(M0, Floor); if StatementBalance + Interest is below Floor, M1 = the full balance
Step 3  Quebec cardholders      M2 = max(M1, 5% × StatementBalance)
Step 4  Minimum payment         MinDue = M2 + PastDue + OverLimit
Step 5  Allocation of a payment Payment = Interest and fees, then balances by the rules below
Step 6  Time to repay           iterate month by month: Interest_k = B_k × APR / 12;
                                Pay_k = max(Floor, Interest_k + p × B_k); B_(k+1) = B_k + Interest_k − Pay_k
                                until B reaches zero
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| p | Percentage of the balance added to interest and fees | decimal | parameter |
| Floor | Minimum payment floor | CAD | parameter |
| StatementBalance | New balance on the statement | CAD | Cardinal |
| Interest, Fees | Interest and fees charged in the cycle | CAD | Cardinal |
| PastDue | Amount of earlier minimum payments not received | CAD | Cardinal |
| OverLimit | Amount by which the balance exceeds the limit, if any | CAD | Cardinal |

## Conventions

- **Past due and over limit.** Any past-due amount and any amount above the credit limit is added in full to the minimum. A balance that is over the limit only because of a hold is not treated as over limit.
- **Small balances.** When the statement balance with interest is below the floor, the minimum is the full balance.
- **Quebec.** A cardholder whose address is in Quebec has a minimum of at least 5% of the statement balance, whatever the formula gives.
- **Due date.** The due date is at least 21 days after the statement date.
- **Allocation of the minimum.** The minimum payment is applied first to interest and fees, then to balances starting with the highest rate.
- **Allocation above the minimum.** Any amount above the minimum is applied to the balance with the highest rate first, then the next highest, and so on. Within a balance of equal rates, the oldest transactions are cleared first. The rule follows the *Bank Act* and is not configurable.
- **Time to repay.** The estimate on the statement rounds the balance up to the next 100 dollars, assumes no new transactions, uses the current purchase rate and shows the time in years and months. For a cardholder in Quebec, the Step 3 minimum is used in the iteration.
- **Rounding.** Interest and minimum payments are rounded to the cent, half up.

## Worked example

Illustrative values, not current parameters. A card has a purchase rate of 19.50%, p = 1.00%, a floor of 10 dollars and a statement balance of 2,400 dollars.

1. Interest for the month at 19.50% / 12: 39.00.
2. M0 = 39.00 + 1.00% × 2,400 = 63.00. The floor of 10 is lower, so the minimum is 63.00.
3. For a Quebec cardholder, 5% × 2,400 = 120.00, so the minimum is 120.00.
4. Iterating Step 6, a balance of 2,400 takes 244 months, 20 years and 4 months, to repay, with total payments of 5,898.60. For a Quebec cardholder it takes 97 months, 8 years and 1 month, and the payments total 3,503.09.

Allocation example: an account has purchases of 2,000 dollars at 19.50%, a cash advance of 500 at 22.50% and a balance transfer of 1,500 at a promotional rate. Interest and fees on the statement are 62.00 and the minimum is 62.00 + 1.00% × 4,000 = 102.00. The cardholder pays 900.

1. Interest and fees take 62.00; the remaining 40.00 of the minimum goes to the cash advance, which has the highest rate, leaving 460.
2. The excess over the minimum is 798.00. The first 460.00 clears the cash advance.
3. The remaining 338.00 goes to purchases, leaving 1,662.00.
4. The promotional balance transfer of 1,500 is untouched.

## Parameters

The calibrated parameters are named here and valued in the *Credit Card Minimum Payment and Payment Allocation: Parameter Schedule*:

- the percentage of balance added to interest and fees;
- the minimum payment floor;
- the small-balance full-payment threshold;
- the shortfall tolerance for a missed payment;
- past-due and over-limit treatment.

## Controls and governance

The Head of Card Services owns the method and the Chief Retail Credit Officer approves changes to the percentage and the floor. Cardinal's calculation is tested against a reference pack at each release, including Quebec addresses and over-limit accounts. Each quarter, statement operations recalculates 150 statements and the repayment estimate, and Finance checks that interest income reconciles to the sub-ledger. The disclosure team confirms that the estimate on the statement matches this method.

## Regulatory basis

The *Bank Act* and the *Financial Consumer Protection Framework Regulations* require that a minimum payment not be due earlier than 21 days after the statement cycle ends, that amounts above the minimum be applied to the highest-rate balance first or pro rata, and that statements show an estimate of the time to repay at the minimum. Quebec's *Consumer Protection Act* requires a minimum of 5% of the balance for cardholders there.

## Related documents

*Credit Card Interest and Grace Period*, *Card Statement Cycle and Interest Charge Review*, *Credit card (all personal cards): Staff Operating Guide*, *Financial Hardship Arrangements*.
