---
title: "Effective Interest Rate Method for Loan Fees and Costs"
id: effective-interest-rate
division: finance
classification: internal
doc_type: calculation-methodology
owner: "Head of Accounting Policy"
version: "2.0"
effective: 2026-02-01
review: 2027-02-01
summary: "How Juniper Bay defers origination fees, broker commissions and cash-back incentives and recognises them in interest income through the effective interest rate, including behavioural lives and catch-up adjustments."
systems: [anchor, keelson, mooring-servicing]
policies: [accounting-policy-manual]
refers_to: [effective-interest-rate-parameters, accounting-policy-manual]
related: [effective-interest-rate-parameters, accounting-policy-manual, finance-accounting-policy-overview, mooring-servicing-system-overview, keelson-system-overview]
---

# Effective Interest Rate Method for Loan Fees and Costs

## Purpose and scope

This methodology sets out how Juniper Bay recognises the fees and costs of making a loan under IFRS 9. Fees received from the borrower, commissions paid to brokers and cash-back incentives are part of the return on the loan, so they are spread over the loan's expected life instead of being booked on the day it is funded. The method applies to mortgages, home equity lines, personal loans, auto loans and similar amortised-cost lending serviced in Mooring Servicing and Keelson, and it is posted to the general ledger in Anchor. Financial Reporting relies on it for interest income, and Management Reporting relies on it for product profitability. Fees that are not part of the effective interest rate, such as service fees for separate services, are covered in the *Accounting Policy Manual*.

## Formula

```text
Step 1  Initial carrying amount
        = Amount advanced - Fees received + Directly attributable costs
          (broker commissions, cash-back incentives, third-party origination costs)
        Net deferred amount = Costs - Fees

Step 2  Expected cash flows
        = Scheduled payments for each month up to the expected life,
          plus the outstanding contractual balance at the end of the expected life

Step 3  Effective interest rate (monthly), r, is the rate such that
        Carrying amount = SUM over t = 1..N of Cash flow(t) / (1 + r)^t

Step 4  Each month
        Interest income = Opening carrying amount x r
        Cash interest   = Opening contractual balance x contract monthly rate
        Amortisation of net deferred amount = Interest income - Cash interest
        Closing carrying amount = Opening carrying amount + Interest income - Payment

Step 5  Catch-up when expected cash flows are revised
        Adjustment = PV of revised cash flows at the original r - Carrying amount
        The adjustment is recognised in interest income in the period of revision.
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Amount advanced | Principal funded to the client | CAD | Mooring Servicing, Keelson |
| Fees received | Origination and commitment fees that are part of the return | CAD | Mooring Servicing, Keelson |
| Directly attributable costs | Broker commissions, cash-back and third-party costs incurred only because the loan was made | CAD | Anchor accruals |
| N | Expected life in months | Months | Parameter schedule, by product |
| r | Monthly effective interest rate | % per month, six decimals | Anchor EIR engine |
| Contract monthly rate | Contract rate converted to the payment frequency | % per month | Mooring Servicing |

## Conventions

- **Compounding and day count:** the effective rate is monthly and compounded monthly. Mortgage contract rates are compounded semi-annually, so the contract monthly rate is (1 + annual rate / 2) to the power of one-sixth, less one.
- **Behavioural life:** N is the expected life, which is shorter than the contractual term because borrowers prepay, refinance or move. The balance expected at month N is treated as repaid at par in Step 2.
- **Fees and costs not capitalised:** items below the capitalisation thresholds are expensed or taken to income when incurred, so that small items do not need individual EIR schedules.
- **Prepayment and repayment:** when a loan is repaid or refinanced earlier than expected, the unamortised net deferred amount is released to interest income in the month of repayment.
- **Portfolio treatment:** homogeneous loans that are funded in the same month and product share one EIR schedule. Individual schedules are kept for commercial loans and for any loan above the portfolio materiality line in the schedule.
- **Impaired loans:** for Stage 3 loans, interest income is calculated on the carrying amount net of the loss allowance, and amortisation of the net deferred amount continues on the schedule.
- **Rounding:** r is held to six decimals; amounts are held to the cent and rounded half up. Any residual from rounding is taken in the last month.

## Worked example

Illustrative values, not current parameters. A CAD 400,000 five-year fixed-rate mortgage at 4.80% compounded semi-annually is amortised over 25 years. The broker is paid CAD 2,640 and the borrower pays an origination fee of CAD 600. The illustrative expected life is 48 months.

1. Contract monthly rate = (1 + 0.048 / 2)^(1/6) - 1 = 0.396058%. Monthly payment = CAD 2,281.09.
2. Carrying amount = 400,000 - 600 + 2,640 = CAD 402,040.00. Net deferred amount = CAD 2,040.00.
3. Contractual balance at month 48 = CAD 363,239.73. Solving Step 3 with 48 payments of CAD 2,281.09 plus that balance gives r = 0.383891% per month.
4. Month 1: interest income = 402,040.00 x 0.383891% = CAD 1,543.39; cash interest = 400,000 x 0.396058% = CAD 1,584.23; amortisation of the net deferred cost = -CAD 40.84, so income is lower than cash interest because costs exceed fees. Closing carrying amount = 402,040.00 + 1,543.39 - 2,281.09 = CAD 401,302.30.
5. At month 12 the carrying amount is CAD 392,998.33. Suppose the expected total life is revised from 48 to 36 months. The present value of the remaining 24 payments and the month-36 balance at the original r is CAD 392,519.40, so the catch-up adjustment is -CAD 478.93, recognised in interest income that month.

## Parameters

The calibrated parameters are the expected life for each product, the capitalisation thresholds for fees and costs, the portfolio materiality line for separate schedules and the size of a change in expected life that triggers a catch-up. Current values are in the *Effective Interest Rate Method for Loan Fees and Costs: Parameter Schedule*.

## Controls and governance

The Head of Accounting Policy owns the method, and changes to behavioural lives are approved by the Accounting Policy Committee and reported to the Audit Committee of the Board when material. Financial Reporting reconciles the EIR sub-ledger in Anchor to Mooring Servicing and Keelson monthly, and re-estimates behavioural lives each quarter using observed prepayment and renewal data from Tributary. Model Risk Management reviews the prepayment curves that feed the lives under the Model Risk Management Policy. External auditors test the schedules and the catch-up adjustments each year.

## Regulatory basis

IFRS 9 Financial Instruments defines the effective interest rate and the treatment of fees and costs that form part of it. Regulatory reporting under OSFI returns uses the resulting amortised cost, and fee disclosure to clients follows the Financial Consumer Protection Framework.

## Related documents

*Accounting Policy Manual*, *Accounting Policy: Unit Overview*, *Mooring Servicing System Overview*, *Keelson System Overview*, *Anchor System Overview*.
