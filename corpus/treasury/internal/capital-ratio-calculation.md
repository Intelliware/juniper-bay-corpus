---
title: "Regulatory Capital Ratio Calculation"
id: capital-ratio-calculation
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Capital Management"
version: "3.3"
effective: 2026-07-01
review: 2027-07-01
summary: "How Juniper Bay builds CET1, Tier 1 and total capital, applies the output floor to risk-weighted assets and compares ratios with regulatory minimums."
systems: [capital-calc, ledgerline]
policies: [capital-management-policy]
refers_to: [capital-ratio-calculation-parameters, capital-management-policy-limits-schedule]
related: [capital-management-policy, treasury-capital-management-procedure, osfi-car-compliance-mapping, capital-and-liquidity-disclosure, leverage-and-tlac-ratios]
---

# Regulatory Capital Ratio Calculation

## Purpose and scope

This methodology explains how Capital Calculation and Reporting in Corporate Treasury calculates Juniper Bay's risk-based capital ratios: Common Equity Tier 1 (CET1), Tier 1 and total capital, each divided by risk-weighted assets (RWA). It describes how the capital components and deductions are built from the general ledger, how RWA are assembled and floored, and how the results are compared with the regulatory minimums and buffers. The ratios are produced daily in Plimsoll for management and quarterly for OSFI's returns and public disclosure through Ledgerline. Internal targets and buffers are in the *Regulatory Capital Ratio Calculation: Parameter Schedule*. The reported CET1 ratio is public; the *Capital and Liquidity Disclosure (Pillar 3 Summary)* gives the current figures.

## Formula

Step 1. Capital:

```text
CET1 = Common shares + Retained earnings + Eligible AOCI + Qualifying minority interests - Regulatory adjustments
Tier 1 = CET1 + Additional Tier 1
Total capital = Tier 1 + Tier 2
```

Regulatory adjustments include goodwill and intangibles net of deferred tax liabilities, deferred tax assets that depend on future profitability, the cash flow hedge reserve (reversed), the shortfall of allowances below IRB expected loss, gains on own credit, defined-benefit pension assets, and amounts above the thresholds for significant investments in financial institutions, mortgage servicing rights and temporary-difference deferred tax assets.

Step 2. Risk-weighted assets and the output floor:

```text
RWA (internal models) = Credit RWA + Counterparty RWA + CVA RWA + 12.5 x Market risk capital + 12.5 x Operational risk capital
RWA (standardized)    = the same components calculated under the standardized approaches
Floored RWA           = max( RWA (internal models) , 67.5% x RWA (standardized) )
```

Step 3. Ratios:

```text
CET1 ratio = CET1 / Floored RWA     Tier 1 ratio = Tier 1 / Floored RWA     Total ratio = Total capital / Floored RWA
```

Step 4. Regulatory minimum for CET1, and headroom:

```text
Minimum = 4.5% + capital conservation buffer 2.5% + D-SIB surcharge 1.0% + Domestic Stability Buffer 3.0% = 11.0%
Headroom = CET1 ratio - Minimum         CAD headroom = CET1 - Minimum x Floored RWA
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Common shares, retained earnings, AOCI | Equity components after consolidation | CAD | Ledgerline, Anchor |
| Regulatory adjustments | Deductions and reversals | CAD | Plimsoll |
| Additional Tier 1, Tier 2 | Qualifying capital instruments after amortization | CAD | Treasury issuance records |
| Credit and other RWA | Risk-weighted assets by risk type | CAD | RiskRate and Meridian through Plimsoll |
| Output floor | Share of standardized RWA that internal-model RWA may not fall below | percent | Public, OSFI |

## Conventions

- The output floor is 67.5%. OSFI phased it in to 67.5% by 2024, and the later scheduled steps were paused; any further increase would come with at least two years' notice.
- Pillar 1 minimums are 4.5% CET1, 6.0% Tier 1 and 8.0% total capital. The capital conservation buffer is 2.5% and the D-SIB surcharge is 1.0%, both met with CET1. The countercyclical buffer is 0% in Canada, with foreign jurisdictions' buffers applied in proportion to exposure.
- The Domestic Stability Buffer (DSB) is set by OSFI each June and December for all D-SIBs, met with CET1. It was reduced from 3.5% to 3.0% effective June 2026. The all-in CET1 minimum is therefore 11.0%, the Tier 1 minimum 12.5% and the total capital minimum 14.5%.
- The IRB inputs follow OSFI's floors on PD, LGD and EAD. The old 1.06 scaling factor no longer applies.
- Capital is measured at period end after the dividends declared. Ratios are shown to two decimal places of a percentage.
- When OSFI changes the DSB, targets are re-based as described in the parameter schedule; this document reflects the buffer in force on its effective date.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD billions.

- Common shares 18.0, retained earnings 41.0 and eligible AOCI 1.2 give 60.2 before adjustments.
- Regulatory adjustments: goodwill and intangibles net of deferred tax liabilities 6.9, deferred tax assets 0.8, cash flow hedge reserve reversal −0.4, IRB allowance shortfall 0.6, own-credit gains 0.1, pension assets 0.3 and threshold deductions 0.5, a total of 8.8. CET1 = 60.2 − 8.8 = 51.4.
- Additional Tier 1 is 5.4 and Tier 2 is 6.1, so Tier 1 is 56.8 and total capital is 62.9.
- RWA: internal-model RWA is 395.0 and standardized RWA is 560.0. The floor is 0.675 × 560.0 = 378.0, so the floor does not bind and floored RWA is 395.0. The ratio of internal-model to standardized RWA is 70.5%.
- CET1 ratio = 51.4 / 395.0 = 13.01%. Tier 1 ratio = 14.38%. Total capital ratio = 15.92%.
- Against the 11.0% minimum, headroom is 2.01 percentage points, or CAD 7.95 billion of CET1.

Floor sensitivity: if standardized RWA were 600.0 instead, the floor would be 405.0 and would bind. Floored RWA rises by 10.0 to 405.0 and the CET1 ratio falls to 51.4 / 405.0 = 12.69%.

## Parameters

The calibrated parameters are the management CET1 target and action trigger, the Tier 1, total capital and leverage targets, the management buffer, the output floor monitoring level and the target-rebasing rule when OSFI changes the DSB. Current values are in the *Regulatory Capital Ratio Calculation: Parameter Schedule*, and the targets also appear in the *Capital Management Policy: Limits and Delegated Authorities Schedule*. Regulatory minimums are public and are not parameters.

## Controls and governance

The Head of Capital Management owns the method. Plimsoll loads Ledgerline and Anchor balances and risk data each day, and Capital Calculation and Reporting reconciles totals to Finance before results are released. Regulatory adjustments are reviewed each quarter with Accounting Policy. Risk Management validates the RWA models under the *Model Risk Management Policy*, and Internal Audit reviews the quarterly return. Moves in the CET1 ratio of more than the monthly tolerance are explained to the Group Treasurer.

## Regulatory basis

OSFI's Capital Adequacy Requirements guideline sets the definitions of capital, the RWA approaches, the output floor, the buffers and the minimums. The Domestic Stability Buffer is announced by OSFI in June and December. Pillar 3 disclosure follows the Basel framework.

## Related documents

*Capital Management Policy*, *Capital Management: Operating Procedure*, *OSFI CAR Compliance Mapping*, *Leverage and TLAC Ratio Calculation*.
