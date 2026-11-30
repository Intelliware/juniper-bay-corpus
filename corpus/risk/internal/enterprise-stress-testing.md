---
title: "Enterprise Stress Testing and Capital Projection"
id: enterprise-stress-testing
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Enterprise Risk and Risk Appetite"
version: "3.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay translates macroeconomic scenarios into credit losses, revenue and risk-weighted assets, projects CET1 over nine quarters and runs reverse stress tests."
systems: [meridian-risk, capital-calc, ifrs9-engine]
policies: [stress-testing-policy, capital-management-policy]
refers_to: [enterprise-stress-testing-parameters]
related: [sop-macro-scenario-generation, stress-testing-policy-limits-schedule, ifrs9-expected-credit-loss, capital-ratio-calculation, osfi-e19-compliance-mapping]
---

# Enterprise Stress Testing and Capital Projection

## Purpose and scope

This methodology explains how Enterprise Risk runs the enterprise-wide stress test and projects capital over a nine-quarter horizon. It covers the group, including Juniper Bay Bank, Wealth, Payments, Capital Markets and Insurance. Results support the internal capital adequacy assessment, the calibration of Board limits, the capital plan and the recovery plan. Corporate Treasury supplies the starting balance sheet and capital plan, and Finance supplies base-case revenue and expense. Scenario design and challenge sit with Enterprise Risk, under the *Enterprise Stress Testing Policy*.

## Formula

```text
Step 1  Scenario translation (per quarter q, per segment s):
          PD_stress(q, s)  = min( 1 ; PD_base(s) × PD multiplier(s, q) )
          LGD_stress(q, s) = min( 1 ; LGD_base(s) + LGD uplift(s, q) )
          Loss(q, s)       = PD_stress × LGD_stress × EAD(q, s) / 4                (quarterly, for the performing book)
          Stressed PCL_q   = Σ over s of Loss(q, s) + stage migration effects from Provision
Step 2  Pre-provision net revenue:  PPNR_q = Net interest income_q + Fee and other revenue_q − Expenses_q   (each stressed)
Step 3  Net income:                 NI_q = (PPNR_q − PCL_q) × (1 − tax rate)
Step 4  Capital roll-forward:       CET1_q = CET1_(q−1) + NI_q − Dividends_q − Buybacks_q ± Other_q
Step 5  Risk-weighted assets:       RWA_q = RWA_(q−1) × (1 + growth_q + migration_q)
Step 6  Ratio and depletion:        CET1 ratio_q = CET1_q / RWA_q;   Depletion = CET1 ratio_0 − min over q of CET1 ratio_q
Step 7  Reverse stress:             find the severity multiplier s* on the scenario such that CET1 ratio(s*) = the target threshold
```

Dividends and buybacks follow the capital plan unless the policy allows a management action, and credit for management actions is always shown separately before and after.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| PD multiplier, LGD uplift | Conditioning of PDs and LGDs on the scenario path | Ratio, percentage points | Meridian, Provision |
| PPNR | Pre-provision net revenue | CAD millions | Finance, Meridian |
| Other | OCI, deductions and other changes to CET1 | CAD millions | Corporate Treasury |
| growth, migration | RWA growth under the plan and RWA inflation from rating migration | Percentage | Plimsoll |
| s* | Severity multiplier in the reverse stress | Ratio | Meridian |

## Conventions

- The horizon is nine quarters starting with the quarter after the latest closed quarter, and each scenario variable has a quarterly path.
- The scenario is applied to the balance sheet as it stands, adjusted for the capital plan; no new business strategy is assumed beyond the plan.
- Stressed PCL is the change in the allowance and write-offs, computed by Provision using the same staging rules as the IFRS 9 methodology.
- Tax is at the statutory rate and deferred tax assets follow the deduction rules in the capital framework.
- Trading and counterparty losses are taken as an instant shock in the first stressed quarter and are added to the quarterly loss.
- The CET1 minimum is tested at every quarter, not only at the end. The result is compared with the regulatory minimum and the internal floors.

## Worked example

Illustrative values, not current parameters. CAD millions.

A bank starts with CET1 of 52,800 and RWA of 400,000, a ratio of 13.20%. Over nine quarters, stressed PPNR is 29,600 and stressed PCL is 21,000. The tax rate is 26.5%. Dividends of 3,900 a year are paid for 2.25 years, and other changes reduce CET1 by 1,100. Stressed RWA is 8.5% higher at the end of the horizon.

1. Net income = (29,600 − 21,000) × (1 − 0.265) = 6,321.
2. Dividends = 3,900 × 2.25 = 8,775.
3. CET1 = 52,800 + 6,321 − 8,775 − 1,100 = 49,246.
4. RWA = 400,000 × 1.085 = 434,000.
5. CET1 ratio = 49,246 / 434,000 = 11.35%, a depletion of 1.85 percentage points from 13.20%.

If the illustrative floor were 9.50%, the result would pass with 1.85 percentage points to spare. In the reverse stress the severity multiplier is raised on the PCL, revenue loss and RWA inflation together until the ratio reaches the chosen threshold, and that multiplier is the distance to breakdown.

## Parameters

The calibrated parameters are the quarterly paths of the severe scenario, the PD multipliers, LGD uplifts and revenue sensitivities that translate it, the RWA migration, and the management buffer over the internal floor. The scenario peaks, the severe depletion tolerance, the post-stress CET1 floor and the management action caps are in the *Enterprise Stress Testing Policy: Limits and Delegated Authorities Schedule*. The translation parameters are in the *Enterprise Stress Testing and Capital Projection: Parameter Schedule*.

## Controls and governance

The Head of Enterprise Risk and Risk Appetite owns the method. The Risk Committee of the Board approves the severe scenario and the Enterprise Risk Committee approves the other scenarios. Model Risk Management validates the translation models, and Finance and Corporate Treasury sign off the inputs they supply. Results are reconciled to the capital plan and the allowance model, and Internal Audit reviews the programme annually.

## Regulatory basis

OSFI's guideline on stress testing (E-18) sets expectations for the programme, including severe but plausible scenarios and reverse stress testing; the guideline on the internal capital adequacy assessment (E-19) links stress results to internal targets. OSFI also runs supervisory exercises on scenarios it sets. This document is not regulatory guidance.

## Related documents

*Macroeconomic Scenario Generation*, *IFRS 9 Expected Credit Loss Calculation*, *Regulatory Capital Ratio Calculation*, *Enterprise Stress Testing Policy*.
