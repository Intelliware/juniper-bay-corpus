---
title: "Third-Party Risk Assessment: Breakwater Vendor"
id: third-party-assessment-08
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-07-09
review: 2027-05-09
summary: "Third-party risk assessment of the Breakwater vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [breakwater, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [breakwater-system-overview, breakwater-recovery-plan, breakwater-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Breakwater Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Breakwater (`breakwater`) |
| Vendor service | Vendor provides the sanctions screening engine used for payments, clients and trade, including list management and fuzzy name matching. |
| Criticality | High |
| Assessment date | 2026-07-09 |
| Due diligence score | 83 out of 100 |
| Estimated exit time | 20 months |
| Fourth parties identified | 3 |
| Residual risk rating | Low to moderate |
| Next full reassessment | 2027-05-09 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Breakwater vendor provides the sanctions screening engine used for payments, clients and trade, including list management and fuzzy name matching. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 83 out of 100. The vendor's independent assurance report was unqualified. Sanctions list updates are delivered promptly and the vendor demonstrated its list quality controls. A sample test of fuzzy matching behaviour against a known set was passed. Financial strength was rated sound.

## Concentration and exit risk

The vendor is one of two main suppliers in its market, which limits alternatives. Three fourth parties provide list data. Estimated exit time of 20 months is driven by the need to re-tune matching thresholds and to run both engines in parallel for a period; the Sanctions Tuning Committee would lead the re-tuning.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. List data provider is a single source for two sanctions lists.
2. Vendor's threshold tuning guidance is generic.
3. Exit plan not tested; a desktop exit exercise is planned.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Low to moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-05-09, or earlier on a material incident, change of control or contract renewal.
