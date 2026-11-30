---
title: "Covered Bond Asset Coverage Test"
id: covered-bond-asset-coverage
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Securitization"
version: "2.0"
effective: 2026-03-02
review: 2027-03-02
summary: "How Juniper Bay tests that the covered bond cover pool is large enough: indexed loan values, asset percentage, the asset coverage test and over-collateralization."
systems: [treasury-ops, mooring-servicing]
refers_to: [covered-bond-asset-coverage-parameters]
related: [treasury-securitization-overview, treasury-securitization-procedure, funding-programmes, alco-minutes-2026-05, liquidity-risk-policy]
---

# Covered Bond Asset Coverage Test

## Purpose and scope

Covered bonds are senior debt issued by Juniper Bay Bank and backed by a pool of uninsured residential mortgages (the cover pool) that stays on the bank's balance sheet but is ring-fenced for bondholders if the bank fails. Investors rely on the pool being worth more than the bonds. This methodology explains the asset coverage test (ACT) that Securitization runs each month to prove it, the indexation of property values that feeds it, and the over-collateralization that follows from it. It covers the registered programme and any series issued under it, and is used by the Head of Securitization, Wholesale Funding and Debt Investor Relations, and ALCO. The asset percentage and the target over-collateralization are in the *Covered Bond Asset Coverage Test: Parameter Schedule*.

## Formula

Step 1. Indexed property value and loan-to-value for each loan:

```text
Indexed value = Valuation at origination or last appraisal x Regional index factor
Indexed LTV   = True balance / Indexed value
```

Step 2. The adjusted balance counted for each loan, which is zero for a loan more than three months in arrears:

```text
Adjusted balance = 0                                    if arrears > 3 months
                 = min( True balance , LTV cap x Indexed value )   otherwise
```

Step 3. The asset coverage test:

```text
A   = min( sum of Adjusted balances , Asset percentage x sum of True balances )
AAA = A + Principal receipts held as cash + Substitute assets - Set-off and other deductions
Test passes if AAA >= Covered bonds outstanding (Canadian-dollar equivalent, after cross-currency swaps)
```

Step 4. Over-collateralization and the maximum issuance supported:

```text
OC (cover pool value over bonds) = Sum of True balances / Covered bonds outstanding - 1
Maximum bonds supported by the test = AAA
Maximum bonds supported by a target OC = Sum of True balances / ( 1 + Target OC )
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| True balance | Outstanding principal and accrued interest of each loan | CAD | Mooring Servicing |
| Regional index factor | Change in a regional house price index since valuation | decimal | Securitization, from an independent index provider |
| LTV cap | Maximum loan-to-value counted for each loan | percent | Programme documents |
| Asset percentage | Share of the pool counted toward the test | percent | Parameter schedule |
| Cash, substitute assets | Principal receipts and eligible liquid assets in the programme accounts | CAD | Sounding Line |
| Covered bonds outstanding | Principal of bonds in issue, converted at the swap rate | CAD | Treasury issuance records |

## Conventions

- The test runs at each month end and on each issuance date. Results are reported to investors in the monthly investor report and to the housing agency that registers the programme.
- Property values are indexed at least quarterly. Falls in the regional index are applied in full to every loan in the region.
- The LTV cap on loans counted in the pool is 80%, in line with the housing agency's programme guide. Only uninsured residential mortgages are eligible.
- A loan is removed from the pool, or counted at zero, once it is more than three months in arrears or breaches an eligibility criterion.
- The valuation calculation and amortization test, used after an issuer event, apply the same logic to an adjusted aggregate amount calculated on a more conservative basis set in the programme documents; Securitization runs it as a monthly shadow calculation.
- Covered bonds outstanding in foreign currency are converted at the swap rate set when the bond was issued.
- Amounts are in CAD millions to one decimal place and ratios to two decimals.
- Covered bond issuance also counts against the share of total assets that OSFI allows to be encumbered by covered bonds.

## Worked example

Illustrative values, not current parameters. Six loan cohorts in the pool, in CAD millions, with an illustrative asset percentage of 95% and the 80% LTV cap.

| Cohort | True balance | Original value | Index factor | Indexed value | Indexed LTV | Adjusted balance |
|---|---|---|---|---|---|---|
| 1 | 1,450 | 2,180 | 1.060 | 2,310.8 | 62.7% | 1,450.0 |
| 2 | 1,820 | 2,650 | 1.024 | 2,713.6 | 67.1% | 1,820.0 |
| 3 | 1,260 | 1,900 | 0.975 | 1,852.5 | 68.0% | 1,260.0 |
| 4 | 990 | 1,210 | 0.982 | 1,188.2 | 83.3% | 950.6 |
| 5 | 1,105 | 1,600 | 1.041 | 1,665.6 | 66.3% | 1,105.0 |
| 6 (4 months in arrears) | 75 | 120 | 0.990 | 118.8 | 63.1% | 0.0 |

- Sum of true balances is 6,700.0 and the sum of adjusted balances is 6,585.6. Cohort 4 is limited by the LTV cap: 0.80 × 1,188.2 = 950.6.
- A = min(6,585.6, 0.95 × 6,700.0 = 6,365.0) = 6,365.0, so the asset percentage binds.
- With cash of 40.0 and no substitute assets or deductions, AAA = 6,365.0 + 40.0 = 6,405.0.
- Covered bonds outstanding are 5,850.0, so the test passes with headroom of 555.0. Over-collateralization is 6,700.0 / 5,850.0 − 1 = 14.53%. The most the test would support is 6,405.0.

## Parameters

The calibrated parameters are the asset percentage, the target over-collateralization, the headroom at which issuance planning begins and the minimum cash held in the programme accounts. Current values are in the *Covered Bond Asset Coverage Test: Parameter Schedule*. The LTV cap and the arrears rule are programme requirements, not parameters.

## Controls and governance

The Head of Securitization owns the method. Mooring Servicing balances are reconciled to the general ledger before each test, and the property index data is sourced independently and checked against a second source. A test result below the headroom trigger is reported to the Group Treasurer on the day, and a failed test is reported to the housing agency and the trustee as the programme documents require. ALCO approves each issuance, and an independent party verifies the test annually. Risk Management reviews the encumbrance effect on liquidity ratios.

## Regulatory basis

Canadian covered bond programmes must be registered under the National Housing Act framework run by the Canada Mortgage and Housing Corporation, which sets the programme guide, the eligibility rules and the minimum over-collateralization. OSFI limits covered bond issuance as a share of total assets. Encumbered assets are excluded from liquidity buffers under the Liquidity Adequacy Requirements.

## Related documents

*Securitization: Unit Overview*, *Securitization: Operating Procedure*, *Funding Programmes*, *Liquidity and Funding Risk Policy*.
