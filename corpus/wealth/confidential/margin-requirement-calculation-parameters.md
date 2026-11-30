---
title: "Margin Requirement Calculation: Parameter Schedule"
id: margin-requirement-calculation-parameters
division: wealth
classification: confidential:wealth
doc_type: parameter-schedule
owner: "Head of Direct Investing"
version: "2.5"
effective: 2026-02-23
review: 2026-08-24
summary: "Current house margin rates above the regulatory minimum, concentration triggers, margin call timing and options margin rates."
systems: [quay, ballast]
products: [direct-investing, full-service-brokerage]
refers_to: [margin-requirement-calculation, direct-investing-pricing-and-parameters]
related: [full-service-brokerage-pricing-and-parameters, wealth-investment-committee-minutes-2026-05, sop-margin-calls-and-liquidation]
---

# Margin Requirement Calculation: Parameter Schedule

## Purpose and status

This schedule holds the calibrated house parameters for *Margin Requirement Calculation*. House rates are never lower than the Canadian Investment Regulatory Organization minimum. Two values come from other documents and are repeated for convenience: a Direct Investing margin account needs at least CAD 11,500 of equity, and a single security above 22% of account equity triggers a review in Full-Service Brokerage accounts (*Full-Service Brokerage Account: Pricing and Risk Parameters*). Quay and Ballast carry copies, and Wealth Risk confirms the match after every change.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| House rate, securities on the reduced margin list | 34% | 2026-02-23 | 32% | Head of Direct Investing with Wealth Risk | A small buffer over the regulatory 30% |
| House rate, securities priced CAD 2.00 or more | 55% | 2026-02-23 | 52% | Head of Direct Investing with Wealth Risk | Adds a buffer for volatile mid-cap names |
| House rate, priced CAD 1.75 to CAD 1.99 | 65% | 2026-02-23 | 62% | Head of Direct Investing with Wealth Risk | Lower-priced stocks are more volatile |
| House rate, priced CAD 1.50 to CAD 1.74 | 85% | 2026-02-23 | 82% | Head of Direct Investing with Wealth Risk | Same |
| House rate, priced below CAD 1.50 | 100% (no loan value) | 2025-06-02 | 100% | Chief Risk Officer's delegate | Matches the regulatory treatment |
| Concentration trigger, Direct Investing | position above 28.5% of the account's market value | 2026-02-23 | 33% | Head of Direct Investing with Wealth Risk | Limits single-name risk in leveraged accounts |
| Concentration add-on | 12 percentage points on the concentrated security | 2026-02-23 | 8 | Head of Direct Investing with Wealth Risk | Reduces loan value on concentrated positions |
| Margin call cure period | 2 business days | 2026-02-23 | 3 business days | Chief Risk Officer's delegate | Shorter exposure to fast markets |
| Liquidation level | equity below 72.5% of margin required | 2026-02-23 | 65% | Chief Risk Officer's delegate | Sells before losses exceed equity |
| Short put, underlying rate | 23.5% of underlying value | 2026-02-23 | 20% | Head of Direct Investing with Wealth Risk | Higher volatility assumption |
| Short put, minimum rate | 11.5% of underlying value | 2026-02-23 | 10% | Head of Direct Investing with Wealth Risk | Floor for deep out-of-the-money options |

## Review triggers

Reviewed every six months and after each CIRO rate change. An earlier review follows a trade-error loss above tolerance in margin accounts, a one-day market fall above 5% on the main equity index, a trading halt affecting several margin securities, or an amendment to the CIRO margin rules.

## Worked example with current values

A Direct Investing margin account holds A (on the reduced margin list) CAD 100,000, B (price CAD 12) CAD 60,000 and C (price CAD 1.65) CAD 40,000. The debit balance is CAD 100,000.

- Market value is 200,000 and equity is 100,000.
- House requirement: A 34% = 34,000; B 55% = 33,000; C 85% = 34,000. Total 101,000. Deficiency is 1,000.
- B is 60,000 ÷ 200,000 = 30% of the account, above the 28.5% trigger, so a 12 percentage point add-on applies: 7,200. The total requirement is 108,200 and the deficiency is 8,200. A margin call is issued with a cure period of 2 business days.
- If equity falls to 70,000 the ratio of equity to requirement is 64.7%, below the 72.5% liquidation level, and positions are sold without a further call.
- A short put on 5 contracts, strike CAD 50, share price CAD 54, premium CAD 2.10: first limb 23.5% × 27,000 − 2,000 = 4,345; second limb 11.5% × 27,000 = 3,105. The requirement is 4,345 plus the 1,050 premium, CAD 5,395.

## Governance

Changes are proposed by the Head of Direct Investing, reviewed by Wealth Risk and approved as shown. Wealth Compliance is notified. Staff must not disclose house rates to clients except as set out in the account agreement.
