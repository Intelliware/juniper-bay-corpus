---
title: "Third-Party Risk Assessment: Crestline Vendor"
id: third-party-assessment-12
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-09-03
review: 2027-07-03
summary: "Third-party risk assessment of the Crestline vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [crestline, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [crestline-system-overview, crestline-recovery-plan, crestline-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Crestline Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Crestline (`crestline`) |
| Vendor service | Vendor provides the front-to-risk trading and risk platform for rates, credit and FX derivatives: pricing, booking, valuation and position keeping for Capital Markets, feeding Meridian. |
| Criticality | Critical |
| Assessment date | 2026-09-03 |
| Due diligence score | 86 out of 100 |
| Estimated exit time | 33 months |
| Fourth parties identified | 6 |
| Residual risk rating | Low to moderate |
| Next full reassessment | 2027-07-03 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Crestline vendor provides the front-to-risk trading and risk platform for rates, credit and FX derivatives: pricing, booking, valuation and position keeping for Capital Markets, feeding Meridian. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 86 out of 100. The independent assurance report was unqualified. The vendor has a strong product governance process, and model validation documentation for pricing models was extensive. Financial strength was rated strong. The on-site assessment confirmed disciplined release management and a tested disaster recovery arrangement.

## Concentration and exit risk

Trading, valuation and risk reporting are concentrated on one platform. Six fourth parties include market data providers. Estimated exit time of 33 months is the longest of the capital markets vendors because of trade population migration, valuation model re-validation and regulatory capital reporting reconciliations.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Market data providers not individually assessed; added to the fourth-party register.
2. Pricing model library requires annual independent re-validation by Model Risk Management.
3. Source code escrow release conditions require refresh.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Low to moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-07-03, or earlier on a material incident, change of control or contract renewal.
