---
title: "Fund Net Asset Value and Management Expense Ratio"
id: fund-nav-and-mer
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Juniper Bay Asset Management"
version: "2.6"
effective: 2026-03-09
review: 2027-03-09
summary: "How Navigator Fund Services calculates daily net asset value per unit by series, accrues fees and expenses, derives the management expense ratio, and handles fair-value pricing and NAV errors."
systems: [fund-admin, galleon]
products: [jb-mutual-funds]
refers_to: [fund-nav-and-mer-parameters, jb-mutual-funds-pricing-and-parameters, sop-fund-nav-oversight]
related: [jb-mutual-funds-operating-guide, wealth-juniper-bay-asset-management-procedure, sop-trade-errors-and-corrections, investment-performance-calculation]
---

# Fund Net Asset Value and Management Expense Ratio

## Purpose and scope

This methodology describes how the net asset value (NAV) per unit of each Juniper Bay Mutual Fund series is calculated every valuation day, how fees and expenses are accrued, how the management expense ratio (MER) and trading expense ratio (TER) are derived, and how pricing problems and NAV errors are handled. The calculation is run by Navigator Fund Services; Galleon supplies portfolio positions and prices, and Juniper Bay Asset Management oversees the process. Unitholders buy and sell at this NAV, so accuracy matters for fairness. Finance, Wealth Operations and the funds' Independent Review Committee rely on the results.

## Formula

**Step 1. Fund assets and liabilities.**

```text
Net assets of the fund = Securities at fair value + Cash + Receivables (accrued income, subscriptions, trades)
                         − Payables (redemptions, trades) − Accrued fees and expenses
```

**Step 2. Allocation to series.** A fund has several series (for example Series A with a trailing commission and Series F for fee-based accounts) that share one portfolio. Each day, portfolio income, gains and losses are allocated to series in proportion to each series' net assets at the start of the day. Series-specific fees and expenses are then deducted from the series.

```text
Series gross share = Fund income and gains for the day × Series opening net assets ÷ Fund opening net assets
Series net assets  = Series opening net assets + Series gross share ± unit activity − Series fees and taxes
```

**Step 3. Fee accrual.**

```text
Daily management fee = Series opening net assets × Annual management fee rate ÷ 365
Daily administration fee = Series opening net assets × Annual fixed administration rate ÷ 365
Sales tax on the fees = (Management fee + Administration fee) × Rate for the unitholder-weighted provinces
```

**Step 4. NAV per unit.**

```text
NAV per unit = Series net assets ÷ Series units outstanding
```

**Step 5. MER and TER.**

```text
MER = (Management fees + Operating expenses + Sales tax, after any waived or absorbed) ÷ Average NAV
TER = Trading costs (commissions and transaction costs) ÷ Average NAV
```

TER is separate from MER; fund expenses shown on Fund Facts are MER plus TER. A fund of funds adds the proportional MER of the funds it holds.

**Step 6. NAV error.**

```text
Error percentage = (Published NAV − Correct NAV) ÷ Correct NAV
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Fair value | Price used for each security | CAD | Galleon, pricing vendors via Navigator |
| Unit activity | Subscriptions and redemptions processed at the day's NAV | CAD | Navigator |
| Fee rates | Management fee by series and fixed administration rate | % a year | Parameter schedule |
| Average NAV | Average of daily NAVs for the period | CAD | Navigator |
| Materiality threshold | Error percentage above which correction is required | % | Parameter schedule |

## Conventions

- NAV is struck once each valuation day after the close of the main markets. Securities use closing prices; those without a price use the last price available, subject to the fair-value triggers in the parameter schedule.
- When a foreign market closes before the funds' valuation and a reference index then moves by more than the fair-value trigger, Navigator applies a fair-value factor to foreign equity holdings.
- Trades are accounted for on the trade date. Subscriptions and redemptions are accounted on the day after receipt.
- Fees accrue daily on an actual-day basis (365 days, including in a leap year).
- NAV per unit is rounded to four decimal places. Units are held to three decimal places.
- Fees waived or absorbed by the manager are excluded from the MER, and the waiver is disclosed.
- Money market funds are valued at amortized cost with a periodic market-value check, as set out in the funds' prospectus.

## Worked example

Illustrative values, not current parameters. A balanced fund has two series. Series A has net assets of CAD 60,000,000 and 4,800,000 units (NAV CAD 12.5000). Series F has net assets of CAD 40,000,000 and 3,500,000 units (NAV CAD 11.4286).

1. The portfolio earns CAD 420,000 of net income and gains for the day. Series A receives 252,000 and Series F 168,000.
2. Assumed fees: Series A management fee 1.60% and Series F 0.75%; both pay a fixed administration rate of 0.12%. Daily management fee: A = 60,000,000 × 1.60% ÷ 365 = 2,630.14; F = 40,000,000 × 0.75% ÷ 365 = 821.92. Daily administration: A = 197.26; F = 131.51.
3. Sales tax at 13% on the fees is 3,194.96 − 2,827.40 = 367.56 for A, and 1,077.37 − 953.43 = 123.94 for F.
4. Series A net assets = 60,000,000 + 252,000 − 3,194.96 = 60,248,805.04; NAV = 12.5518. Series F net assets = 40,000,000 + 168,000 − 1,077.37 = 40,166,922.63; NAV = 11.4763.
5. MER for the year: management fees 1,230,000, operating expenses 210,000, sales tax 187,200 and waived fees 70,000, on an average NAV of 95,000,000. MER = (1,230,000 + 210,000 + 187,200 − 70,000) ÷ 95,000,000 = 1.64%. With trading costs of 118,000, the TER is 0.12% and fund expenses are 1.76%.
6. A NAV error: Series A published at 12.4620 when the correct NAV was 12.4350. The error is 0.2171% and affects 4,800,000 units, a dollar difference of CAD 129,600 across the series. A purchaser of 5,000 units overpaid CAD 135.
7. Fair-value pricing: a reference index moves 2.1% after a foreign market closes. With CAD 18,000,000 of exposure and an assumed sensitivity of 0.92, the fair-value adjustment is 18,000,000 × 2.1% × 0.92 = CAD 347,760.

## Parameters

The calibrated parameters are the management fee by series, the fixed administration rate by series, the NAV error materiality thresholds (fund and investor level), the fair-value trigger and the stale-price rule. Current values are in the *Fund Net Asset Value and Management Expense Ratio: Parameter Schedule*, and the Series A management fees are also in *Juniper Bay Mutual Funds: Pricing and Risk Parameters*. This document states none of them.

## Controls and governance

The Head of Juniper Bay Asset Management owns the method. Navigator reconciles unit counts and cash daily; Juniper Bay Asset Management performs an independent price and NAV review each morning, following *Fund NAV Oversight* (SOP). Errors above the materiality threshold are escalated the same day and corrected under the NAV error procedure and *Trade Errors and Corrections* (SOP). The funds' Independent Review Committee is informed of material errors. Fee changes need approval by the Wealth Investment Committee and notice to unitholders as the securities laws require.

## Regulatory basis

National Instrument 81-106 (Investment Fund Continuous Disclosure) governs NAV calculation, MER and TER reporting; National Instrument 81-101 governs Fund Facts; and National Instrument 81-102 governs fund operations including money market funds. Total cost reporting amendments to National Instrument 31-103 and National Instrument 81-106, effective January 1, 2026, make fund expenses visible in dollars to clients. Industry guidance on NAV errors informs the materiality approach.

## Related documents

*Juniper Bay Mutual Funds: Staff Operating Guide*, *Juniper Bay Asset Management: Unitholder NAV Review and Sign-off Procedure*, *Fund NAV Oversight* (SOP), *Trade Errors and Corrections* (SOP), *Investment Performance Calculation*.
