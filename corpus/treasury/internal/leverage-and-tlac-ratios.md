---
title: "Leverage and TLAC Ratio Calculation"
id: leverage-and-tlac-ratios
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Capital Management"
version: "2.6"
effective: 2026-07-01
review: 2027-07-01
summary: "How Juniper Bay calculates the leverage ratio exposure measure, the D-SIB leverage buffer, and the TLAC and TLAC leverage ratios."
systems: [capital-calc]
policies: [capital-management-policy]
refers_to: [leverage-and-tlac-ratios-parameters, capital-management-policy-limits-schedule]
related: [capital-ratio-calculation, capital-management-policy, osfi-tlac-compliance-mapping, treasury-wholesale-funding-and-debt-investor-relations-overview, capital-and-liquidity-disclosure]
---

# Leverage and TLAC Ratio Calculation

## Purpose and scope

Risk-based capital ratios depend on risk weights. Two other measures do not: the leverage ratio, which compares Tier 1 capital with a measure of total exposure, and the loss-absorbing capacity measures, which test whether Juniper Bay holds enough capital and bail-in debt for a resolution. This methodology explains how Plimsoll calculates the leverage exposure measure, the leverage ratio, the total loss-absorbing capacity (TLAC) ratio and the TLAC leverage ratio. They are calculated monthly for management, quarterly for OSFI and for public disclosure, and relied on by the Head of Capital Management, Wholesale Funding and ALCO. Internal targets and issuance triggers are in the *Leverage and TLAC Ratio Calculation: Parameter Schedule*.

## Formula

Step 1. Leverage exposure measure:

```text
Exposure = On-balance-sheet exposures (excluding derivatives and securities financing, net of Tier 1 deductions)
         + Derivative exposures: 1.4 x ( replacement cost + potential future exposure ) under SA-CCR
         + Securities financing transaction exposures, after eligible netting, plus counterparty add-on
         + Off-balance-sheet items: notional x credit conversion factor (at least 10%)
```

Step 2. Ratios:

```text
Leverage ratio       = Tier 1 capital / Exposure
TLAC ratio           = ( Tier 1 + Tier 2 + eligible bail-in debt ) / Risk-weighted assets
TLAC leverage ratio  = ( Tier 1 + Tier 2 + eligible bail-in debt ) / Exposure
```

Step 3. Eligible bail-in debt is senior unsecured debt issued under the bail-in regime with at least 365 days to contractual maturity. As the remaining term falls below 365 days, the debt stops counting:

```text
Available TLAC at date d = Tier 1 + Tier 2 + sum of eligible debt with maturity - d > 365 days
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Tier 1, Tier 2 | Regulatory capital | CAD | Plimsoll |
| Replacement cost, PFE | Derivative current exposure and potential future exposure under SA-CCR | CAD | Meridian |
| SFT exposure | Securities financing exposure after netting | CAD | Margin Call, Ledgerline |
| CCF | Credit conversion factor for off-balance-sheet items | percent | OSFI's Leverage Requirements |
| Eligible bail-in debt | Senior unsecured debt meeting the TLAC criteria | CAD | Treasury issuance records |
| RWA | Floored risk-weighted assets from the capital ratio calculation | CAD | Plimsoll |

## Conventions

- The leverage ratio minimum is 3.0%, plus a D-SIB leverage buffer of 0.5% met with Tier 1 capital, so the expectation for Juniper Bay is 3.5%.
- SA-CCR uses an alpha of 1.4. Derivative exposures are netted where legally enforceable netting agreements exist, and variation margin received in cash reduces replacement cost under OSFI's conditions.
- Off-balance-sheet commitments carry a credit conversion factor of at least 10% even if they are unconditionally cancellable.
- The TLAC risk-based ratio and the TLAC leverage ratio each have a regulatory minimum set in OSFI's TLAC guideline. The risk-based minimum is expressed as a percentage of RWA plus the Domestic Stability Buffer. A parent-company (solo) TLAC measure is also reported.
- Eligible debt falls out of TLAC at 365 days to maturity, so the forecast of available TLAC runs the debt maturity ladder forward each month.
- Both ratios use the quarter-end balance for regulatory reporting and month-end for management.
- Results are shown to two decimal places of a percentage.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD billions, using the capital position from *Regulatory Capital Ratio Calculation*: Tier 1 of 56.8, Tier 2 of 6.1 and floored RWA of 395.0.

- On-balance-sheet exposures: 1,060.0.
- Derivatives: replacement cost 6.5 and potential future exposure 5.5. Exposure = 1.4 × (6.5 + 5.5) = 16.8.
- Securities financing: 38.0 after netting and the counterparty add-on.
- Off-balance-sheet: unconditionally cancellable commitments of 120.0 at 10% give 12.0, and other commitments of 100.0 at 40% give 40.0, so 52.0 in total.
- Exposure measure = 1,060.0 + 16.8 + 38.0 + 52.0 = 1,166.8. Leverage ratio = 56.8 / 1,166.8 = 4.87%, above the 3.5% expectation.
- Available TLAC = 56.8 + 6.1 + 49.5 of eligible senior debt = 112.4. TLAC ratio = 112.4 / 395.0 = 28.46%. TLAC leverage ratio = 112.4 / 1,166.8 = 9.63%.
- Forward look: if 18.0 of the eligible debt falls below 365 days to maturity in the next twelve months and nothing is issued, available TLAC drops to 94.4, the TLAC ratio to 23.90% and the TLAC leverage ratio to 8.09%.

## Parameters

The calibrated parameters are the internal leverage and TLAC targets, the TLAC escalation trigger, the TLAC leverage target, the forecast TLAC ratio that starts issuance planning, the maturity ladder limit and the exposure planning contingency. Current values are in the *Leverage and TLAC Ratio Calculation: Parameter Schedule*; the targets also appear in the *Capital Management Policy: Limits and Delegated Authorities Schedule*. Regulatory minimums are public and are not parameters.

## Controls and governance

The Head of Capital Management owns the method. Plimsoll takes exposures from Ledgerline, Meridian and Margin Call, and debt data from Treasury issuance records, with reconciliation to Finance before release. The maturity ladder is reviewed each month with Wholesale Funding and Debt Investor Relations, who plan issuance. The Group Treasurer reports ratios and forecasts to ALCO monthly. Changes to eligibility judgements are agreed with Legal and Finance.

## Regulatory basis

OSFI's Leverage Requirements guideline defines the exposure measure and the D-SIB leverage buffer. OSFI's TLAC guideline defines eligible instruments, the minimums and the solo TLAC framework. The Domestic Stability Buffer is set by OSFI each June and December.

## Related documents

*Regulatory Capital Ratio Calculation*, *Capital Management Policy*, *OSFI TLAC Compliance Mapping*, *Capital and Liquidity Disclosure (Pillar 3 Summary)*.
