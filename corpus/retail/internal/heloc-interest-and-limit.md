---
title: "Home Equity Line Interest and Readvanceable Limit"
id: heloc-interest-and-limit
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Mortgages and Home Equity"
version: "1.5"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay accrues daily interest on home equity lines, posts it monthly, recalculates the available limit on readvanceable mortgages each night and qualifies a line at its full limit."
systems: [keelson, mooring-servicing]
products: [home-equity-line]
policies: [residential-mortgage-underwriting]
refers_to: [heloc-interest-and-limit-parameters, home-equity-line-pricing-and-parameters]
related: [sop-heloc-limit-review, sop-prime-rate-change-processing, home-equity-line-operating-guide, home-equity-line-product-sheet, mortgage-debt-service-qualification]
---

# Home Equity Line Interest and Readvanceable Limit

## Purpose and scope

This methodology describes how the Juniper Home Equity Line accrues interest, how the interest is posted, how the available limit is recalculated each night as the amortizing mortgage is paid down, and how a line is qualified at its full limit. It applies to the revolving line component, which is serviced in Keelson, and to the amortizing mortgage components in Mooring Servicing that sit under the same combined limit. Mortgage specialists, servicing staff, underwriters and the Head of Retail Credit Risk Strategy rely on it.

## Formula

```text
Step 1  Line rate                  rate = Prime + spread
Step 2  Daily interest             I_d = Balance_EOD × rate / 365
Step 3  Monthly interest charge    Interest = sum of I_d over the statement period
Step 4  Minimum payment            Min = Interest + fees
Step 5  Combined limit             Global = min(80% × Value, Approved global limit)
Step 6  Available line limit       Line_limit = min(Approved line limit, Global − sum of amortizing balances, 65% × Value)
Step 7  Available credit           Available = Line_limit − Line balance
Step 8  Qualification payment      PMT_q = payment on the full line limit over 25 years at rate Q = max(rate + 2.00%, 5.25%)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Prime | Juniper Bay Bank prime rate | decimal | Treasury, loaded to Keelson |
| spread | Margin over prime by pricing tier | decimal | Keelson |
| Balance_EOD | Line balance at the end of the day | CAD | Keelson |
| Value | Appraised value of the property at origination or the last revaluation | CAD | Bayline |
| Approved line limit | Revolving limit approved by underwriting | CAD | Bayline |
| Approved global limit | Total approved across the line and the mortgage segments | CAD | Bayline |
| sum of amortizing balances | Balances of the mortgage segments under the same charge | CAD | Mooring Servicing |

## Conventions

- **Day count.** Actual days over 365, including leap years. Interest is simple on the daily balance and is not compounded daily.
- **Posting.** Interest is charged on the statement date. Unpaid interest becomes part of the balance and bears interest from the next day.
- **Rate changes.** A prime change applies from the business day it takes effect; days before the change use the old rate.
- **Nightly recalculation.** After the mortgage servicing batch, Keelson recalculates Step 6 for every combined limit. The revolving portion never exceeds 65% of the property value, and the total of all segments never exceeds 80%. The limit rises automatically as principal on the amortizing segments is repaid, up to the approved line limit.
- **Falling value.** A new valuation that lowers Value can reduce Line_limit below the balance. The client is not asked to repay at once; the line is frozen to new advances and the client is told in writing. See *Readvanceable Mortgage Limit Recalculation and Review*.
- **Overlimit.** An advance that would take the balance above the available limit is declined, apart from a small tolerance for interest and fees posting.
- **Consent.** The bank cannot increase a credit limit without the client's express consent each time; Step 6 only reflects the readvance already agreed in the commitment.
- **Rounding.** Daily interest is carried to six decimals and the charge is rounded to the cent, half up.

## Worked example

Illustrative values, not current parameters. A line has a rate of 5.60% (prime 5.10% plus 0.50%). In a 30-day statement period the balance is 40,000 dollars for 12 days and 55,000 for 18 days.

1. Sum of balances times days: 40,000 × 12 + 55,000 × 18 = 1,470,000.
2. Interest = 1,470,000 × 5.60% / 365 = 225.53.

For the limit, a property is valued at 820,000 dollars. The combined limit approved is 656,000 dollars, which is 80% of Value. The approved line limit is 300,000 and the amortizing mortgage balance is 372,000.

3. Cap on the revolving portion: 65% × 820,000 = 533,000.
4. Room under the combined limit: 656,000 − 372,000 = 284,000.
5. Line_limit = min(300,000; 284,000; 533,000) = 284,000.
6. When the mortgage balance falls to 340,000, the room is 316,000, so Line_limit = min(300,000; 316,000; 533,000) = 300,000 and the client has readvanced 16,000 without a new application.

For qualification, a 150,000 dollar limit at a rate of 5.60% is qualified at Q = max(7.60%, 5.25%) = 7.60%. The payment over 25 years with monthly payments is 1,118.26.

## Parameters

The calibrated parameters are named here and valued in the *Home Equity Line Interest and Readvanceable Limit: Parameter Schedule*:

- spread over prime by pricing tier;
- minimum line limit;
- overlimit tolerance.

The maximum line per client and the bureau score floor are in *Juniper Home Equity Line: Pricing and Risk Parameters*.

## Controls and governance

The Head of Mortgages and Home Equity owns the method and the Chief Retail Credit Officer approves any change to the caps. Keelson and Mooring Servicing balances are reconciled each night; a break stops the recalculation and raises an incident. Finance reconciles interest income to the general ledger monthly. A second analyst checks a sample of 50 recalculated limits each quarter and reports any breach of the 65% or 80% caps to Retail Credit Risk Strategy. Rate changes follow *Prime Rate Change Processing*.

## Regulatory basis

OSFI Guideline B-20 limits the revolving portion of a readvanceable mortgage to 65% of the property value and the combined loan to 80%, and expects a line to be qualified on an amortizing basis at its full limit. The *Financial Consumer Protection Framework Regulations* require an information box and monthly statements for lines of credit, and the *Bank Act* requires express consent for any credit limit increase.

## Related documents

*Readvanceable Mortgage Limit Recalculation and Review*, *Prime Rate Change Processing*, *Juniper Home Equity Line: Staff Operating Guide*, *Mortgage Debt Service Ratios and Qualifying Rate*.
