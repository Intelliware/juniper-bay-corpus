---
title: "Liquidity Coverage Ratio Calculation"
id: lcr-calculation
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Liquidity Management"
version: "3.1"
effective: 2026-05-01
review: 2027-05-01
summary: "How Juniper Bay calculates the Liquidity Coverage Ratio from high-quality liquid assets, 30-day outflows and capped inflows."
systems: [treasury-ops, tributary, ledgerline]
policies: [liquidity-risk-policy]
refers_to: [lcr-calculation-parameters, liquidity-risk-policy-limits-schedule]
related: [liquidity-risk-policy, treasury-liquidity-management-procedure, osfi-lar-compliance-mapping, capital-and-liquidity-disclosure, nsfr-calculation]
---

# Liquidity Coverage Ratio Calculation

## Purpose and scope

The Liquidity Coverage Ratio (LCR) measures whether Juniper Bay holds enough unencumbered high-quality liquid assets (HQLA) to cover its net cash outflows over a 30-day stress. This methodology explains how Corporate Treasury produces the ratio each business day, on a consolidated basis and for each significant currency. Liquidity Management, the Chief Financial Officer, the Chief Risk Officer and ALCO rely on it, and Ledgerline uses the month-end result for the OSFI return. The management limit, the early-warning level and the operating band are calibrated values held in the *Liquidity Coverage Ratio Calculation: Parameter Schedule* and the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*.

## Formula

Step 1. HQLA after haircuts and composition caps:

```text
Level 2A (after haircut) = 0.85 x L2A market value
Level 2B (after haircut) = 0.50 x L2B market value
Adjustment for the 15% cap on L2B = max( L2B_h - 15/85 x (L1 + L2A_h), L2B_h - 15/60 x L1, 0 )
Adjustment for the 40% cap on L2 = max( L2A_h + L2B_h - Adj15 - 2/3 x L1, 0 )
HQLA = L1 + L2A_h + L2B_h - Adj15 - Adj40
```

Step 2. Net cash outflows over 30 calendar days:

```text
Outflows = sum of balance_i x run-off rate_i
Inflows  = sum of contractual inflow_j x inflow rate_j
Net cash outflows = Outflows - min( Inflows , 75% x Outflows )
```

Step 3. The ratio:

```text
LCR = HQLA / Net cash outflows
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| L1, L2A, L2B | Market value of unencumbered Level 1, 2A and 2B assets | CAD | Sounding Line, Ledgerline |
| Balance_i | Liability or commitment balance in outflow category i | CAD | Ledgerline, Tributary |
| Run-off rate | Share of the balance assumed to leave within 30 days | percent | OSFI's Liquidity Adequacy Requirements (LAR) |
| Inflow rate | Share of a contractual inflow counted | percent | LAR |

## Conventions

- The ratio is produced daily and filed with OSFI monthly. The daily figure is the one that management limits are tested against.
- Assets are counted at market value on the calculation date, net of any encumbrance. A security pledged for more than 30 days is excluded.
- Level 1 includes cash, central bank reserves, and Government of Canada, provincial and National Housing Act mortgage-backed securities. Level 2A assets take a 15% haircut and Level 2B assets a 50% haircut.
- Deposits are classed by LAR category: retail stable, retail less stable, rate-sensitive and intermediated (partnership) deposits, operational, and non-operational by counterparty type. The 2026 LAR refined the intermediated category by insured status, transactional use and the client's relationship with the intermediary, and simplified the definition of rate-sensitive retail deposits. Tributary holds the mapping from product to category and the Head of Liquidity Management approves changes.
- Contingent derivative collateral flows use the largest 30-day net flow over a 24-month look-back.
- Foreign-currency ratios use the same method with assets and outflows in that currency. Balances are translated at the day's closing rate.
- Rounding: balances to the dollar, ratios to one decimal place of a percentage.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD billions.

HQLA: L1 80.0, L2A 60.0 and L2B 16.0. After haircuts L2A is 51.0 and L2B is 8.0. The 15% cap does not bind (the adjustment is zero). Level 2 is 59.0, which is above two-thirds of Level 1 (53.33), so the 40% cap binds and the adjustment is 5.67. HQLA = 80.0 + 51.0 + 8.0 − 5.67 = 133.33, and Level 2 is exactly 40% of the total.

| Outflow category | Balance | Run-off | Outflow |
|---|---|---|---|
| Retail stable deposits | 250 | 5% | 12.5 |
| Retail less stable deposits | 180 | 10% | 18.0 |
| Rate-sensitive and intermediated deposits (illustrative rate) | 36 | 20% | 7.2 |
| Uninsured operational deposits | 72 | 25% | 18.0 |
| Non-operational, non-financial corporates | 90 | 40% | 36.0 |
| Non-operational, financial institutions | 30 | 100% | 30.0 |
| Secured funding against Level 2A | 24 | 15% | 3.6 |
| Undrawn retail commitments | 100 | 5% | 5.0 |
| Undrawn corporate credit facilities | 75 | 10% | 7.5 |
| Undrawn corporate liquidity facilities | 12 | 30% | 3.6 |
| **Total outflows** | | | **141.4** |

Inflows: non-financial corporate loans 44 at 50% is 22.0; loans to financial institutions 14 at 100% is 14.0; retail loans 26 at 50% is 13.0. Total inflows are 49.0, below the cap of 75% × 141.4 = 106.05, so the cap does not bind. Net cash outflows are 141.4 − 49.0 = 92.4. LCR = 133.33 / 92.4 = 144.3%.

## Parameters

The calibrated parameters are the management minimum, the early-warning level, the contingency funding plan stage 1 trigger, the target operating band, the foreign currency minimum, the management overlay on rate-sensitive deposit run-off and the internal cap on the Level 2 share of HQLA. Current values are in the *Liquidity Coverage Ratio Calculation: Parameter Schedule*; the limits themselves are also listed in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*. Regulatory run-off and haircut rates are public and are not parameters.

## Controls and governance

The Head of Liquidity Management owns the method. Sounding Line and Tributary data are reconciled to Ledgerline each morning, and the Liquidity Management team investigates differences above its tolerance before the ratio is published. Changes to category mappings follow maker-checker with Finance. Liquidity and IRRBB Oversight in Risk Management recalculates the ratio monthly and independently. Methodology changes are reviewed by ALCO. Breaches and early-warning movements follow the escalation steps in the *Liquidity Management: Operating Procedure*.

## Regulatory basis

The LCR is set by OSFI's Liquidity Adequacy Requirements guideline, which applies the Basel framework in Canada with its own run-off categories. OSFI's *Liquidity Principles* guideline (B-6) sets expectations for governance and stress testing. LAR 2026 took effect on 1 May 2026.

## Related documents

*Liquidity and Funding Risk Policy*, *Liquidity Management: Operating Procedure*, *OSFI LAR Compliance Mapping*, *Capital and Liquidity Disclosure (Pillar 3 Summary)*, *Net Stable Funding Ratio Calculation*.
