---
title: "CORRA Compounded in Arrears"
id: corra-compounding
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Global Markets – Rates"
version: "1.5"
effective: 2026-01-12
review: 2027-01-12
summary: "How Juniper Bay compounds CORRA in arrears for loans and swaps, with a lookback and observation shift, the index method and actual/365 accrual."
systems: [crestline, fathom]
related: [bond-pricing-and-accrued-interest, derivative-valuation-and-ipv, rates-derivatives-operating-guide, corporate-lending-operating-guide, capital-markets-global-markets-rates-overview]
---

# CORRA Compounded in Arrears

## Purpose and scope

The Canadian Dollar Offered Rate (CDOR) was permanently discontinued after 28 June 2024, and bankers' acceptances ended with it. Floating-rate Canadian-dollar loans, swaps and other derivatives now reference the Canadian Overnight Repo Rate Average (CORRA), an overnight rate. This methodology explains how Crestline and Fathom turn daily CORRA fixings into the rate for an interest period, so that a corporate loan and the swap that hedges it accrue the same way. It applies to commercial and corporate loans, overnight index swaps and other CORRA-linked trades. It uses market conventions only, so no parameter schedule exists.

## Formula

Step 1. Compounded CORRA over an interest period of d calendar days, with n business-day fixings:

```text
Product   = product for i = 1..n of ( 1 + CORRA(i - L) x n_i / 365 )
Rate      = ( Product - 1 ) x 365 / d
```

CORRA(i − L) is the fixing L business days before day i (the lookback). Under observation shift, n_i is the number of calendar days the fixing applies for in the shifted observation period, so rates and weights move together. A Friday fixing normally carries a weight of 3.

Step 2. The same rate from the published CORRA compounded index:

```text
Rate = ( Index_end / Index_start - 1 ) x 365 / d
```

Index_start and Index_end are the index values on the observation period's first and last dates.

Step 3. Interest on a loan:

```text
Interest = Principal x ( Rate + Margin ) x d / 365
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| CORRA(i) | Overnight fixing for business day i | percent | Ticker, from the administrator |
| L | Lookback in business days | count | Facility terms in Fathom, or swap confirmation in Crestline |
| n_i | Calendar days the fixing carries | days | Crestline calendar |
| d | Calendar days in the interest period | days | Facility terms |
| Index | Compounded CORRA index | level | Ticker |
| Margin | Credit spread over compounded CORRA | decimal | Facility terms |

## Conventions

- Day count is actual/365 for the rate, the loan and the swap. A leap year does not change the divisor.
- Loans follow the market working group's recommendation of a two-business-day lookback with observation shift and no lockout. Swaps use the same convention for the floating leg so the hedge matches the loan.
- A holiday has no fixing. The last fixing before the holiday applies over the holiday, so its weight is larger.
- Payment on swaps is annual above one year and at maturity for one year or less, with a two-business-day payment delay.
- Legacy contracts that converted from CDOR carry a fixed credit adjustment spread, shown separately from the margin.
- The product is carried to eight decimals; the rate is rounded to four decimals as a percentage, and interest to the cent.
- A forward-looking term CORRA may be used for loans where a facility specifies it; the compounded method here is the default.

## Worked example

Illustrative values, not current parameters. A CAD 50,000,000 loan has an interest period from Monday 5 October 2026 to Monday 19 October 2026, so d = 14. Monday 12 October is Thanksgiving, with no fixing. With a two-business-day lookback and observation shift, the observation period runs from Thursday 1 October to Thursday 15 October.

| Fixing date | Illustrative CORRA | Days n_i | Factor |
|---|---|---|---|
| Thu 1 Oct | 2.2500% | 1 | 1.00006164 |
| Fri 2 Oct | 2.2510% | 3 | 1.00018501 |
| Mon 5 Oct | 2.2490% | 1 | 1.00006162 |
| Tue 6 Oct | 2.2520% | 1 | 1.00006170 |
| Wed 7 Oct | 2.2480% | 1 | 1.00006159 |
| Thu 8 Oct | 2.2500% | 1 | 1.00006164 |
| Fri 9 Oct | 2.2530% | 4 | 1.00024690 |
| Tue 13 Oct | 2.2470% | 1 | 1.00006156 |
| Wed 14 Oct | 2.2500% | 1 | 1.00006164 |

The weights sum to 14. Friday 9 October carries 4 days because Monday is a holiday. The product of the factors is 1.00086363, so the rate is (1.00086363 − 1) × 365 / 14 = 2.2516%.

With an illustrative margin of 1.40%, interest is CAD 50,000,000 × (0.022516 + 0.0140) × 14 / 365 = CAD 70,030.66, of which CAD 43,181.34 comes from compounded CORRA and CAD 26,849.32 from the margin.

Index check: if the index is 104.26500000 on the first date and 104.35504606 on the last, then (104.35504606 / 104.26500000 − 1) × 365 / 14 = 2.2516%, the same rate. Operations uses the index method to cross-check the daily product, and a difference above 0.0001 percentage points is investigated.

## Parameters

None. Lookback length and margin are set per facility or confirmation, not calibrated by the bank.

## Controls and governance

The Head of Global Markets – Rates owns this method. Fathom computes loan accruals and Crestline computes swap accruals; Capital Markets Middle Office reconciles both to the administrator's index each business day. Interest period notices sent to clients show the lookback, the rate and the margin separately. Conversion of legacy loans is approved by Commercial Credit and Legal, not by this document.

## Regulatory basis

CORRA is administered by the Bank of Canada. The Canadian Alternative Reference Rate working group recommends the lookback and observation-shift conventions used here. Legacy derivatives followed the ISDA fallback to compounded CORRA plus a fixed spread adjustment.

## Related documents

*Bond Pricing, Accrued Interest and Yield*, *Derivative Valuation and Independent Price Verification*, *Interest Rate Derivatives: Staff Operating Guide*, *Corporate Lending: Staff Operating Guide*.
