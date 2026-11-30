---
title: "Personal Loan Amortization and Cost of Borrowing"
id: personal-loan-amortization-and-apr
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Personal Lending"
version: "2.1"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay calculates instalment loan payments and schedules, daily interest on lines of credit, the cost of borrowing and annual percentage rate, and early payoff."
systems: [keelson]
products: [personal-loan, personal-loc]
policies: [retail-credit-policy]
refers_to: [personal-loan-amortization-and-apr-parameters, personal-loan-pricing-and-parameters]
related: [sop-personal-loan-funding, personal-loan-operating-guide, personal-loc-operating-guide, retail-personal-lending-procedure, card-interest-and-grace-period]
---

# Personal Loan Amortization and Cost of Borrowing

## Purpose and scope

This methodology explains how Keelson calculates the payment and amortization schedule of an instalment personal loan, the daily interest on a personal line of credit, the cost of borrowing and annual percentage rate (APR) that must be disclosed, and the payoff amount when a loan is repaid early. It applies to the Personal Loan and the Personal Line of Credit. Lending staff, the funding team, the disclosure team and servicing staff rely on it.

## Formula

```text
Step 1  Rate per period          r = annual rate / m        (m = payments a year; nominal rate compounded at the payment frequency)
Step 2  Payment                  PMT = P × r / (1 − (1 + r)^−n)
Step 3  Amortization row k       Int_k = B_(k−1) × r;  Prin_k = PMT − Int_k;  B_k = B_(k−1) − Prin_k
Step 4  Line of credit interest  I_d = Balance_EOD × rate / 365; charged monthly
Step 5  Cost of borrowing        C = sum of all payments + other included charges − P
Step 6  Average principal        P_avg = average of the principal outstanding at the start of each period (before that period's payment)
Step 7  APR                      APR = C / (T × P_avg) × 100,  where T is the term in years
Step 8  Early payoff             Payoff = B + interest accrued to the payoff date − unearned non-interest charges
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| P | Amount advanced | CAD | Keelson |
| n | Number of payments | count | Keelson |
| m | Payments per year, usually 12 | count | Keelson |
| B_k | Balance after payment k | CAD | Keelson |
| C | Cost of borrowing | CAD | calculated |
| T | Term in years | years | Keelson |
| P_avg | Average principal outstanding | CAD | calculated |

## Conventions

- **Compounding.** Loans compound at the payment frequency. Payments apply to interest and charges first, then principal.
- **Rounding.** The payment is rounded to the cent. The final payment is adjusted to clear the balance, so it can differ slightly from the regular payment.
- **Cost of borrowing.** Interest and any charge that the client must pay to get the loan count: administration fees, required insurance, required appraisals. Optional insurance, default charges, prepayment charges, registry fees and overdraft charges do not.
- **APR.** The APR is calculated on the formula in the *Financial Consumer Protection Framework Regulations*. A month is one-twelfth of a year, a week one-fifty-second and a day one-three-hundred-sixty-fifth. The APR may be rounded to the nearest one-eighth of a percentage point, and Keelson does so for disclosure.
- **Line of credit.** Interest uses the actual days and 365-day year on the end-of-day balance and is charged monthly. Unpaid interest is added to the balance.
- **Early payoff.** A client may repay a personal loan at any time without a penalty. Interest stops on the payoff date, and the part of any non-interest charge relating to the unexpired term is refunded in proportion to the time left.
- **Rate limit.** No APR may be set above the criminal interest rate of 35%. Keelson blocks any loan whose disclosed APR is above it.
- **Disclosure.** The information box shows the payment, the total cost of borrowing and the APR before the client signs.

## Worked example

Illustrative values, not current parameters. A client borrows 10,000 dollars for 36 months at 9.00% nominal, with monthly payments, and pays a required administration fee of 99 dollars at funding.

1. r = 9.00% / 12 = 0.75% a month.
2. PMT = 10,000 × 0.0075 / (1 − 1.0075^−36) = 318.00.
3. The final payment is 317.88, so total payments = 35 × 318.00 + 317.88 = 11,447.88 and interest = 1,447.88.
4. Cost of borrowing C = 1,447.88 + 99 = 1,546.88.
5. The principal outstanding at the start of each of the 36 months averages P_avg = 5,362.55.
6. APR = 1,546.88 / (3 × 5,362.55) × 100 = 9.6153%, which rounds to 9.625% for disclosure. Without the fee the APR equals the 9.00% rate.

After 12 payments the balance is 6,960.66. If the client pays the loan off 10 days later, accrued interest is 6,960.66 × 9.00% × 10 / 365 = 17.16. The unearned part of the fee is 99 × 24 / 36 = 66.00, refunded.

For a line of credit with a rate of 7.60%, a balance of 6,000 dollars for 12 days and 7,500 for 18 days costs (6,000 × 12 + 7,500 × 18) × 7.60% / 365 = 43.10 in a 30-day month.

## Parameters

The calibrated parameters are named here and valued in the *Personal Loan Amortization and Cost of Borrowing: Parameter Schedule*:

- the rate grid by risk tier and term;
- the maximum loan amount by tier;
- the tier boundaries on the application score.

The auto-decline cut-offs and the maximum term are set in *Personal loan: Pricing and Risk Parameters*, and the minimum loan amount is a product configuration in Keelson, not a policy value.

## Controls and governance

The Head of Personal Lending owns the method and the Chief Retail Credit Officer approves rate changes. Keelson's amortization and APR engine is tested at each release against a pack of 120 reference loans. Before a loan is funded, a second person in the funding team checks that the disclosed payment and APR match the recalculated values, as described in *Personal Loan and Line of Credit Funding*. Finance reconciles interest income monthly. A disclosure error is a compliance incident and the client is made whole.

## Regulatory basis

The *Bank Act* and the *Financial Consumer Protection Framework Regulations* define the cost of borrowing and the APR, require the information box and allow prepayment of a non-mortgage loan without penalty with a refund of unearned non-interest charges. The *Criminal Code* limits the interest rate to a criminal rate of 35% APR from 2025. Optional creditor insurance is governed by the framework's consent rules and is not part of the cost of borrowing unless required.

## Related documents

*Personal Loan and Line of Credit Funding*, *Personal loan: Staff Operating Guide*, *Personal line of credit: Staff Operating Guide*, *Credit Card Interest and Grace Period*.
