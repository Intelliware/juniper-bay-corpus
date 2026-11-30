---
title: "Fee-Based Account Billing"
id: fee-based-account-billing
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Full-Service Brokerage"
version: "2.1"
effective: 2026-02-02
review: 2027-02-02
summary: "How advisory fees on fee-based accounts are calculated: household tiers, fee base exclusions, quarterly billing in advance, flow adjustments and sales tax."
systems: [ballast, tiller]
products: [full-service-brokerage, harbour-balanced]
policies: [suitability-standard]
refers_to: [fee-based-account-billing-parameters, full-service-brokerage-pricing-and-parameters, sop-fee-based-billing-run]
related: [full-service-brokerage-operating-guide, relationship-disclosure, wealth-full-service-brokerage-procedure, investment-performance-calculation]
---

# Fee-Based Account Billing

## Purpose and scope

This methodology explains how Juniper Bay Wealth calculates the advisory fee on fee-based accounts in the Full-Service Brokerage programme. It covers household tier pricing, the assets that are charged, billing in advance, adjustments for large deposits and withdrawals, and sales tax. The Harbour managed portfolios have their own public fee schedule, billed monthly in arrears on the value in each band, as set out in the *Relationship Disclosure* document; they follow the same accrual and tax rules but not the quarterly billing cycle. Advisors, Wealth Operations and the client reporting team rely on the result. Ballast bills; Tiller supplies managed portfolio values.

## Formula

**Step 1. Fee base.**

```text
Household assets = Market value of all eligible accounts in the household
Fee base = Household assets − Excluded assets
```

Excluded assets are cash above the cash exclusion share of household assets, and any proprietary fund series that already carries a management fee for the same advice.

**Step 2. Annual fee, tiered (marginal).**

```text
Annual fee = Σ over tiers (Fee base in the tier × Tier rate)
Effective rate = Annual fee ÷ Fee base
```

**Step 2a. Annual fee, blended (grandfathered households only).**

```text
Annual fee = Fee base × Single rate for the bracket the fee base falls into
```

**Step 3. Quarterly bill in advance.**

```text
Quarterly fee = Annual fee × Days in quarter ÷ 365 (366 in a leap year)
```

**Step 4. Intra-quarter flow adjustment.** If a net deposit or withdrawal to the household is at or above the flow threshold, Ballast revalues the fee for the remaining days.

```text
Adjustment = (Annual fee on the new base − Annual fee on the old base) × Days remaining ÷ 365
```

A positive result is billed, and a negative result is credited.

**Step 5. Discount and tax.** An approved discount reduces the effective rate by a number of percentage points, within the advisor's delegated authority.

```text
Discount = Fee base × Discount in percentage points × Days in quarter ÷ 365
Net fee  = Quarterly fee + Adjustment − Discount
Sales tax = Net fee × Rate for the client's province of residence
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Market value | Closing market value on the billing date, including accrued income | CAD | Ballast |
| Tier rate, breakpoints | The schedule for the programme | % a year, CAD | Parameter schedule |
| Cash exclusion share | Maximum cash charged, as a share of household assets | % | Parameter schedule |
| Flow threshold | Net flow that triggers an adjustment | CAD | Parameter schedule |
| Days | Actual calendar days | days | Ballast |
| Sales tax rate | HST or GST and provincial tax for the client's province | % | Tax Desk |

## Conventions

- Households are formed in Compass from accounts linked by the client. Fees are allocated back to accounts in proportion to each account's share of the fee base.
- Billing is in advance on the first business day of each fiscal quarter, using the previous day's closing value. Accounts opened mid-quarter are billed for the days remaining.
- Fees on registered plans are paid from the plan itself. Fees on non-registered accounts may be paid from a nominated account in the household. The Suitability and Best Interest Standard requires this choice to be explained to the client.
- Cash and proprietary funds are excluded as above; accrued income is included.
- A minimum quarterly fee applies per household. Amounts round to the cent.
- Where a household drops below the programme minimum, the advisor decides under the Suitability and Best Interest Standard whether to move it to commission pricing at the next quarter.
- Sales tax is calculated per province and shown on the invoice.

## Worked example

Illustrative values, not current parameters. A household in Ontario has CAD 1,900,000 in eligible accounts, of which CAD 346,000 is cash.

1. An assumed cash exclusion of 10% of household assets allows 190,000 of cash, so 156,000 is excluded. Fee base = 1,744,000.
2. Assumed tiers: 1.42% on the first 500,000, 1.10% on the next 500,000 and 0.88% above 1,000,000. Annual fee = 7,100 + 5,500 + 744,000 × 0.88% (6,547.20) = CAD 19,147.20. Effective rate = 1.10%.
3. Quarter of 92 days: quarterly fee = 19,147.20 × 92 ÷ 365 = CAD 4,826.14. HST at 13% is CAD 627.40, a total of CAD 5,453.54.
4. On day 30 the client deposits CAD 200,000, above an assumed threshold. The extra fee on the new base is 200,000 × 0.88% = 1,760 a year; for 62 remaining days the adjustment is 1,760 × 62 ÷ 365 = CAD 298.96, plus HST of CAD 38.86.
5. A blended schedule at an assumed single rate of 1.00% would give CAD 17,440 a year, CAD 1,707.20 less, which shows why advisors compare both before moving a household between schedules.

## Parameters

The calibrated parameters are the tier rates and breakpoints for each programme, the blended rates for grandfathered households, the cash exclusion share, the minimum quarterly fee, the flow threshold and the advisor discount limits. Current values are in the *Fee-Based Account Billing: Parameter Schedule*. Discount authority, the fee-based eligibility minimum and the commission cap are also in *Full-Service Brokerage Account: Pricing and Risk Parameters*.

## Controls and governance

The Head of Full-Service Brokerage owns the method. Wealth Operations runs the billing in Ballast and compares the run to the prior quarter; any account whose fee moved by more than a fixed tolerance is reviewed before release. Discounts are recorded in Compass and reviewed quarterly by Wealth Compliance. Fee errors are reversed and the client is refunded with interest under *Fee-Based Billing Run* (SOP) and the Fair Treatment Policy. Annual fees are also reported in dollars under the client reporting rules.

## Regulatory basis

National Instrument 31-103 requires firms to disclose operating charges and, annually, to report charges and compensation in dollars. Total cost reporting amendments, effective January 1, 2026, add fund expenses to those reports. Conflicts of interest in fee arrangements are managed under the conflict rules for dealers and the CIRO rules. Sales tax follows the Excise Tax Act and provincial rules.

## Related documents

*Full-Service Brokerage Account: Staff Operating Guide*, *Relationship Disclosure*, *Full-Service Brokerage: Daily Trade Supervision and Exception Review Procedure*, *Investment Performance Calculation*, *Fee-Based Billing Run* (SOP).
