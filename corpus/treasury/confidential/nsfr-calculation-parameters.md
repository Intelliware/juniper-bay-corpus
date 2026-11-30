---
title: "Net Stable Funding Ratio Calculation: Parameter Schedule"
id: nsfr-calculation-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Liquidity Management"
version: "1.8"
effective: 2026-02-01
review: 2027-02-01
summary: "Current management minimum, planning trigger and forecast floor for the Net Stable Funding Ratio, with a worked example."
systems: [treasury-ops, ledgerline]
policies: [liquidity-risk-policy]
refers_to: [nsfr-calculation, liquidity-risk-policy-limits-schedule]
related: [liquidity-risk-policy, treasury-liquidity-management-procedure, alco-terms-of-reference, risk-appetite-framework-limits-schedule]
---

# Net Stable Funding Ratio Calculation: Parameter Schedule

## Purpose

This schedule holds the calibrated values used with the *Net Stable Funding Ratio Calculation*. The management minimum is also set in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*, which is the source of record; the trigger and the forecast floor are set here. All three sit above the Board floor in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*.

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Management NSFR minimum | 108% | 2026-02-01 | 107% | Risk Committee of the Board | Margin above the Board floor sized to the quarterly movement in retail deposit mix |
| NSFR planning trigger | 111.5% | 2026-02-01 | 110.0% | ALCO | Starts term funding work with enough lead time to issue |
| Forecast floor, each quarter-end in the 12-month plan | 109.5% | 2026-02-01 | 108.5% | ALCO | The term funding plan must not forecast a quarter-end below this |

The trigger is tested on the monthly internal ratio. The regulatory ratio is filed quarterly, so a month-end reading below the trigger does not on its own change a filing.

## Actions at each level

- At the trigger, the Head of Liquidity Management gives the Group Treasurer a funding action proposal within 10 business days. The proposal names the term issuance, balance sheet change or both that restore the ratio.
- Below the forecast floor in any plan quarter, the Head of Wholesale Funding and Debt Investor Relations adjusts the term funding plan, and ALCO approves the revision.
- At the management minimum, the Chief Financial Officer and the Chief Risk Officer are told the same day.

## Review triggers

The schedule is reviewed ahead of its date when OSFI revises the NSFR factors, when the ratio falls below 112.5% at two consecutive month-ends, or when a product launch moves more than CAD 15 billion of balances between ASF or RSF buckets. ALCO approves changes to the trigger and floor, and the Risk Committee of the Board approves changes to the minimum.

## Worked example with current values

At a month end, Required Stable Funding is CAD 612.0 billion and Available Stable Funding is CAD 674.0 billion.

- NSFR = 674.0 / 612.0 = 110.1%.
- This is above the management minimum of 108% and the forecast floor of 109.5%, but below the planning trigger of 111.5%, so the funding action proposal is due within 10 business days.
- Reaching the trigger needs ASF of 1.115 × 612.0 = CAD 682.4 billion, which is CAD 8.4 billion more. Term debt of more than one year carries an ASF factor of 100%, and if the proceeds are held as central bank reserves (RSF factor 0%), CAD 8.4 billion of new term issuance closes the gap.
