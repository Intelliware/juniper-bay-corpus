---
title: "Commercial Cash Flow and Debt Service Coverage"
id: commercial-debt-service-coverage
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Commercial Credit Adjudication"
version: "2.3"
effective: 2026-03-02
review: 2027-03-02
summary: "How Commercial Credit Adjudication normalizes EBITDA and calculates debt service coverage, fixed charge coverage, leverage, sensitivity cases and covenant tests."
systems: [fathom, riskrate]
products: [commercial-term-loan]
policies: [wholesale-credit-policy]
refers_to: [commercial-debt-service-coverage-parameters, sop-covenant-compliance-review]
related: [commercial-term-loan-operating-guide, commercial-commercial-credit-adjudication-procedure, sop-annual-credit-review, abl-borrowing-base]
---

# Commercial Cash Flow and Debt Service Coverage

## Purpose and scope

This methodology sets out how Business and Commercial Banking measures a borrower's capacity to repay from operating cash flow. It applies to mid-market term loans, operating lines with a term component and equipment loans where the borrower is an operating company. Commercial real estate and agricultural borrowers use their own sizing methods (*Commercial Real Estate Loan Sizing* and *Agricultural Borrowing Capacity*). Credit adjudicators, relationship directors, the Commercial Credit Forum and the annual review team rely on the result, and Fathom stores the covenant definitions that the same formulas feed.

## Formula

**Step 1. Normalized EBITDA.**

```text
Normalized EBITDA = Reported EBITDA (trailing 12 months)
                    + Eligible add-backs
                    − Non-recurring gains
```

Eligible add-backs are one-time costs that adjudication has seen evidence for (restructuring, litigation, a plant closure). Their total is capped at a share of reported EBITDA set in the parameter schedule. Anything above the cap is ignored, not carried forward.

**Step 2. Debt service coverage ratio (DSCR).**

```text
DSCR = (Normalized EBITDA − Cash taxes − Unfunded capex − Distributions)
       ÷ (Cash interest + Scheduled principal)
```

**Step 3. Fixed charge coverage ratio (FCCR).**

```text
FCCR = (Normalized EBITDA − Cash taxes − Unfunded capex − Distributions)
       ÷ (Cash interest + Scheduled principal + Capital lease payments)
```

**Step 4. Leverage.**

```text
Senior debt to EBITDA = Senior funded debt ÷ Normalized EBITDA
Total debt to EBITDA  = (Senior + subordinated funded debt) ÷ Normalized EBITDA
```

**Step 5. Sensitivity cases.** Recalculate Steps 2 and 4 with normalized EBITDA reduced by the downside percentage, and again with cash interest on floating-rate debt increased by the rate shock. The combined case applies both.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Reported EBITDA | Earnings before interest, tax, depreciation and amortization, trailing four quarters | CAD | Fathom financial spreading |
| Add-backs | Eligible one-time costs | CAD | Fathom, with adjudicator evidence |
| Cash taxes | Income taxes paid in the period | CAD | Fathom |
| Unfunded capex | Capital spending not financed by new debt | CAD | Fathom |
| Distributions | Dividends and owner draws | CAD | Fathom |
| Scheduled principal | Contractual principal due in the next 12 months | CAD | Fathom loan schedule |
| Funded debt | Interest-bearing debt at the test date | CAD | Fathom |
| Risk rating | Borrower risk rating that selects the thresholds | 1 to 8 | RiskRate |

## Conventions

- Cash interest and principal are the next 12 months for underwriting (forward-looking) and the last four quarters for covenant tests (historical).
- Financial statements follow the basis defined in the credit agreement. Where the agreement freezes accounting before IFRS 16, lease costs stay in EBITDA and operating lease liabilities stay out of funded debt.
- Tests run on a rolling four-quarter basis, quarterly. A quarter with negative EBITDA is used as reported, never floored at zero.
- A ratio is shown to two decimals and compared without further rounding. A DSCR of exactly the minimum passes.
- If the denominator is zero (an interest-only facility with no principal and no interest due), the ratio is reported as not meaningful and leverage governs.
- All amounts are in Canadian dollars; foreign-currency debt converts at the Bank of Canada daily rate on the test date.

## Worked example

Illustrative values, not current parameters. A manufacturing borrower reports trailing EBITDA of CAD 5,240,000.

1. Add-backs: restructuring 310,000 plus one-time legal 120,000 = 430,000 (8.2% of reported EBITDA, assumed inside the cap). Non-recurring gain on an asset sale: 175,000. Normalized EBITDA = 5,240,000 + 430,000 − 175,000 = 5,495,000.
2. Cash taxes 640,000, unfunded capex 520,000, distributions 450,000. Numerator = 5,495,000 − 1,610,000 = 3,885,000.
3. Cash interest 1,180,000 plus scheduled principal 1,420,000 = 2,600,000. DSCR = 3,885,000 ÷ 2,600,000 = 1.49x.
4. Capital lease payments of 140,000 give a denominator of 2,740,000, so FCCR = 1.42x.
5. Senior debt 9,800,000 and subordinated debt 4,500,000: senior leverage 1.78x, total leverage 2.60x.
6. Downside case with EBITDA down 20% to 4,396,000: DSCR = 2,786,000 ÷ 2,600,000 = 1.07x and total leverage 3.25x.
7. Rate shock of 2.00 percentage points on the 9,800,000 of floating senior debt adds 196,000 of interest; DSCR on normalized EBITDA is 1.39x. Both shocks together give 1.00x (0.996 before rounding).

The adjudicator compares each result with the minimum or maximum for the borrower's rating and sector.

## Parameters

The calibrated parameters are: minimum DSCR and minimum FCCR by risk rating band, maximum senior and total leverage by band, the cyclical-sector adjustments, the add-back cap, the downside percentage, the rate shock and the minimum stressed DSCR. Current values are in the *Commercial Cash Flow and Debt Service Coverage: Parameter Schedule*. This document never states them.

## Controls and governance

The Head of Commercial Credit Adjudication owns the method. Parameter changes go through the Commercial Credit Forum and, where they would breach the Wholesale Credit Policy, the Senior Credit Committee. A second adjudicator re-performs the normalization for every facility above the relationship director limit. Fathom spreads are reconciled to the borrower's statements at each annual review, and breaches found by covenant testing follow *Covenant Compliance Review* (SOP).

## Regulatory basis

OSFI expects federally regulated banks to underwrite and monitor credit prudently, with documented repayment capacity analysis, under its supervisory expectations for credit risk management. Risk ratings that select the thresholds come from RiskRate, which supports the internal ratings approach in OSFI's Capital Adequacy Requirements Guideline.

## Related documents

*Commercial Term Loan: Staff Operating Guide*, *Credit Adjudication Turnaround and Escalation Procedure*, *Annual Credit Review* (SOP), *Covenant Compliance Review* (SOP), *Asset-Based Lending Borrowing Base*.
