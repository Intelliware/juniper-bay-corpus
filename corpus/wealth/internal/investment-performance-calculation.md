---
title: "Investment Performance Calculation"
id: investment-performance-calculation
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Juniper Bay Asset Management"
version: "3.0"
effective: 2026-01-19
review: 2027-01-19
summary: "How Juniper Bay Wealth calculates time-weighted, Modified Dietz and money-weighted returns, annualizes them, and reports them gross and net of fees against a benchmark."
systems: [tiller, galleon, ballast]
refers_to: [investment-performance-calculation-parameters, sop-performance-reporting]
related: [fee-based-account-billing, wealth-juniper-bay-asset-management-procedure, harbour-balanced-operating-guide, wealth-wealth-operations-procedure]
---

# Investment Performance Calculation

## Purpose and scope

This methodology explains how Juniper Bay measures the return on a client account, a managed portfolio and a composite of similar portfolios. Three measures are used: the time-weighted return, which judges the manager and ignores the timing of client flows; a flow-weighted approximation (Modified Dietz) used where daily valuation is not practical; and the money-weighted return, which is shown on client reports because it reflects the client's own experience. Advisors, portfolio managers, the client reporting team and the Wealth Investment Committee rely on the results. Tiller values managed portfolios, Galleon holds model portfolios and benchmarks, and Ballast holds accounts and flows.

## Formulas

**Time-weighted return (TWR), daily.** Value the account at the close of each day. Where a deposit or withdrawal arrives at the start of the next day, close the sub-period and start a new one.

```text
r(sub-period) = Ending value ÷ (Beginning value + Flow at the start) − 1
TWR = (1 + r1) × (1 + r2) × ... × (1 + rn) − 1
```

**Modified Dietz.** For periods valued only at the ends, weight each flow by the share of the period it was in the account.

```text
R = (EMV − BMV − ΣCF) ÷ (BMV + Σ(w × CF))
w = (Calendar days in period − Day of flow) ÷ Calendar days in period
```

A flow after the close of day D counts from day D+1, so a flow on the last day has no weight.

**Money-weighted return (MWR).** The annual rate r that solves

```text
BMV × (1 + r)^T + Σ CF × (1 + r)^(T − t) = EMV     (T and t in years)
```

Tiller solves this by iteration.

**Linking and annualizing.**

```text
Cumulative return = (1 + R1) × (1 + R2) × ... − 1
Annualized return = (1 + Cumulative return)^(365 ÷ Days) − 1     (periods over one year only)
```

**Gross and net.** Net of fees is the client return: the closing value is after the advisory fee and other charges are deducted. Gross of fees adds the fees back to the closing value (and removes them from flows). Gross returns are used for manager and composite comparison; net returns are used for client reporting.

**Benchmark comparison.** Excess return = Account return − Benchmark return for the same period, with the benchmark rebalanced on the portfolio's rebalancing dates.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| BMV, EMV | Beginning and ending market value, including accrued income | CAD | Tiller, Ballast |
| CF | External cash flow: deposits and withdrawals, including fee payments sourced externally | CAD | Ballast |
| w | Weight of a flow | fraction | Calculated |
| Benchmark return | Return of the blended index | % | Galleon |

## Conventions

- Valuation uses closing prices, with accrued income. Trades are recorded on trade date. Income is recorded when earned.
- Flows are external only: contributions, withdrawals, transfers in and out. Dividend reinvestment and internal switches are not flows.
- Periods under one year are shown as cumulative; they are never annualized.
- The client's reports show the money-weighted return, net of fees, for one, three, five and ten years and since inception, as required by the securities rules, with the change in market value and cumulative deposits and withdrawals.
- Returns are shown to two decimal places and calculated unrounded. Negative returns are shown with a minus sign.
- When a large flow occurs, the method requires revaluation on the flow date (see parameters), so a Modified Dietz period is split and the pieces linked.
- Where a day's valuation is missing (a market holiday or a data fault), the prior value is carried forward.

## Worked example

Illustrative values, not current parameters. An account starts the year at CAD 600,000.

1. Day 91 close: value 628,000. A deposit of CAD 60,000 arrives at the start of day 92. Day 274 close: value 706,000. A withdrawal of CAD 35,000 is taken at the start of day 275. Year-end value is CAD 710,000.
2. Sub-period returns: 628,000 ÷ 600,000 − 1 = 4.667%; 706,000 ÷ (628,000 + 60,000) − 1 = 2.616%; 710,000 ÷ (706,000 − 35,000) − 1 = 5.812%.
3. TWR = 1.04667 × 1.02616 × 1.05812 − 1 = 13.65%.
4. Modified Dietz on the same year: weights 274/365 = 0.7507 for the deposit and 91/365 = 0.2493 for the withdrawal. Numerator = 710,000 − 600,000 − 25,000 = 85,000 (net flows are 60,000 − 35,000). Denominator = 600,000 + 60,000 × 0.7507 − 35,000 × 0.2493 = 636,315. R = 13.36%.
5. Money-weighted return by iteration: 13.36%. Dietz and the true rate are close because the flows are small and mid-year.
6. Fees of CAD 7,200 were deducted during the year. Adding them back to the closing value, the gross-of-fee Dietz return is (85,000 + 7,200) ÷ 636,315 = 14.49%.
7. If three successive annual returns link to a cumulative 26.74%, the annualized return is 1.2674^(1/3) − 1 = 8.22%.

## Parameters

The calibrated parameters are the large-flow revaluation threshold at account level, the composite-level large-flow threshold, the minimum portfolio size for composite inclusion, the timing rules for new and terminated portfolios, and the minimum account age for reporting returns. Current values are in the *Investment Performance Calculation: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Juniper Bay Asset Management owns the method. Performance is calculated in Tiller and re-performed independently by the performance measurement team each month for a sample of accounts and for every composite. Differences above a tolerance are investigated before reports are released under *Performance Reporting* (SOP). Model changes follow the Model Risk Management Policy. Composites are reviewed annually, and the use of any external standard such as the Global Investment Performance Standards is documented and verified separately.

## Regulatory basis

National Instrument 31-103 requires a report on investment performance that shows the annualized money-weighted total percentage return, net of charges, and the change in market value, to clients annually, and CIRO rules apply the same requirements to investment dealers. Marketing of performance follows securities advertising rules. The Global Investment Performance Standards are voluntary and govern composite presentation.

## Related documents

*Fee-Based Account Billing*, *Juniper Bay Asset Management: Unitholder NAV Review and Sign-off Procedure*, *Harbour Balanced: Staff Operating Guide*, *Performance Reporting* (SOP).
