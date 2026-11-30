---
title: "Net Stable Funding Ratio Calculation"
id: nsfr-calculation
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Liquidity Management"
version: "2.4"
effective: 2026-05-01
review: 2027-05-01
summary: "How Juniper Bay calculates the Net Stable Funding Ratio from available and required stable funding factors, including the derivative and off-balance-sheet add-ons."
systems: [treasury-ops, ledgerline]
policies: [liquidity-risk-policy]
refers_to: [nsfr-calculation-parameters, liquidity-risk-policy-limits-schedule]
related: [lcr-calculation, liquidity-risk-policy, treasury-liquidity-management-overview, osfi-lar-compliance-mapping, funding-programmes]
---

# Net Stable Funding Ratio Calculation

## Purpose and scope

Where the Liquidity Coverage Ratio looks at 30 days, the Net Stable Funding Ratio (NSFR) asks whether Juniper Bay's funding over a one-year horizon is stable enough for the assets it holds. This methodology explains how Corporate Treasury weights liabilities and capital by their stability and assets by their liquidity and maturity, and how derivatives and commitments are added. It is produced quarterly for the OSFI return, and monthly internally, on a consolidated basis. The Head of Liquidity Management, ALCO and Wholesale Funding use it to plan term funding. The management minimum and trigger are in the *Net Stable Funding Ratio Calculation: Parameter Schedule*.

## Formula

```text
NSFR = Available Stable Funding (ASF) / Required Stable Funding (RSF)

ASF = sum of ( liability or capital balance_i x ASF factor_i )

RSF = sum of ( asset balance_j x RSF factor_j )
      + derivative add-on
      + off-balance-sheet add-on

Derivative add-on = net derivative assets x 100%  +  gross derivative liabilities x 5%
Off-balance-sheet add-on = undrawn committed facilities x 5%
```

Net derivative assets are derivative assets less derivative liabilities after eligible variation margin, floored at zero.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Balance | Carrying amount of the liability, capital or asset | CAD | Ledgerline, Sounding Line |
| ASF factor | Stability weight of a liability, from 0% to 100% | percent | OSFI's Liquidity Adequacy Requirements (LAR) |
| RSF factor | Funding requirement weight of an asset, from 0% to 100% | percent | LAR |
| Residual maturity | Time to contractual maturity, banded under 6 months, 6 to 12 months and over 1 year | months | Ledgerline |

## Conventions

- Factors by ASF bucket: 100% for regulatory capital and liabilities with one year or more to run; 95% for stable retail and small-business deposits; 90% for less stable ones; 50% for operational deposits, for funding under one year from non-financial corporates, sovereigns and public sector entities, and for six to twelve month funding from financial institutions; 0% for other funding under six months from financial institutions and for other liabilities.
- Factors by RSF bucket: 0% for cash and central bank reserves; 5% for unencumbered Level 1 assets; 10% for loans to financial institutions under six months secured by Level 1; 15% for Level 2A; 50% for Level 2B and for loans under one year to non-financial borrowers; 65% for residential mortgages and loans over one year with a risk weight of 35% or less; 85% for other performing loans over one year and for securities that are not HQLA; 100% for non-performing and encumbered assets and fixed assets.
- Encumbered assets take a higher factor as the encumbrance lengthens, and assets encumbered for a year or more take 100%, even when they would otherwise qualify for a lower factor. The LAR sets the intermediate steps.
- Insured mortgages securitized through the National Housing Act mortgage-backed securities and Canada Mortgage Bond programmes are mapped using the interdependent treatment in the LAR where the conditions are met; Securitization confirms eligibility each quarter.
- Balances are taken at quarter end for the regulatory ratio and at month end internally. Rounding is to one decimal place of a percentage.
- Any liability or asset with no mapping is given the least favourable factor until Liquidity Management assigns one.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD billions.

| Funding | Balance | Factor | ASF |
|---|---|---|---|
| Capital and liabilities of one year or more | 160 | 100% | 160.0 |
| Stable retail and small-business deposits | 230 | 95% | 218.5 |
| Less stable retail and small-business deposits | 190 | 90% | 171.0 |
| Operational deposits | 70 | 50% | 35.0 |
| Under one year, non-financial corporates, sovereigns, PSEs | 110 | 50% | 55.0 |
| Financial institutions, 6 to 12 months | 20 | 50% | 10.0 |
| Financial institutions, under 6 months | 45 | 0% | 0.0 |
| Other liabilities | 30 | 0% | 0.0 |
| **Total ASF** | | | **649.5** |

| Assets | Balance | Factor | RSF |
|---|---|---|---|
| Cash and central bank reserves | 30 | 0% | 0.0 |
| Unencumbered Level 1 | 120 | 5% | 6.0 |
| Level 2A | 30 | 15% | 4.5 |
| Level 2B | 10 | 50% | 5.0 |
| Loans to financial institutions under 6 months, secured by Level 1 | 20 | 10% | 2.0 |
| Loans under one year to non-financial borrowers | 110 | 50% | 55.0 |
| Mortgages and loans over one year, risk weight 35% or less | 420 | 65% | 273.0 |
| Other performing loans over one year | 230 | 85% | 195.5 |
| Fixed assets and non-performing loans | 15 | 100% | 15.0 |
| Derivative add-on: net assets 6.0 at 100% plus gross liabilities 22.0 at 5% | | | 7.1 |
| Off-balance-sheet add-on: undrawn commitments 180 at 5% | | | 9.0 |
| **Total RSF** | | | **572.1** |

NSFR = 649.5 / 572.1 = 113.5%.

## Parameters

The calibrated parameters are the management minimum, the planning trigger and the planning buffer used when forecasting term funding needs. Current values are in the *Net Stable Funding Ratio Calculation: Parameter Schedule*. The management minimum is also shown in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*. Regulatory factors are public and are not parameters.

## Controls and governance

The Head of Liquidity Management owns the method. Product-to-factor mappings are held in Sounding Line and Ledgerline and are changed by maker-checker with Finance. Balances are reconciled to the general ledger before the ratio is released, and Liquidity and IRRBB Oversight in Risk Management recalculates it each quarter. ALCO reviews the ratio and the forward term funding plan.

## Regulatory basis

The NSFR is set by OSFI's Liquidity Adequacy Requirements guideline, which implements the Basel framework for Canadian banks and is reported quarterly. OSFI's *Liquidity Principles* guideline (B-6) sets expectations for funding strategy.

## Related documents

*Liquidity Coverage Ratio Calculation*, *Liquidity and Funding Risk Policy*, *Liquidity Management: Unit Overview*, *Funding Programmes*.
