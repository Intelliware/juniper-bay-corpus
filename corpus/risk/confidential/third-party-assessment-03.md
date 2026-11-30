---
title: "Third-Party Risk Assessment: Pilot Vendor"
id: third-party-assessment-03
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-04-23
review: 2027-02-23
summary: "Third-party risk assessment of the Pilot vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [pilot, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [pilot-system-overview, pilot-recovery-plan, pilot-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Pilot Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Pilot (`pilot`) |
| Vendor service | Vendor provides the retail credit decision engine used for cards, personal loans, lines of credit and overdraft. |
| Criticality | High |
| Assessment date | 2026-04-23 |
| Due diligence score | 76 out of 100 |
| Estimated exit time | 18 months |
| Fourth parties identified | 4 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-02-23 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Pilot vendor provides the retail credit decision engine used for cards, personal loans, lines of credit and overdraft. It executes the scorecards and strategies owned by Retail Credit Risk Strategy. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 76 out of 100. Assurance coverage was strong on availability and security. Model governance evidence is a weakness: the vendor supplies a bureau-score integration component whose logic is partly proprietary, which required Model Risk Management to agree an enhanced back-testing approach under the Model Risk Management Policy. Financial strength was rated sound.

## Concentration and exit risk

Decisioning is concentrated in a single engine with no hot standby. Four fourth parties, including a credit bureau data provider, provide data feeds. Estimated exit time of 18 months reflects strategy re-implementation and parallel run for each product, and is shorter than for the core platforms because strategies are held in Juniper Bay-owned configuration.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Proprietary bureau-score component limits full validation; compensating back-testing is in place.
2. Release notes for minor versions arrive late, creating change risk for strategy deployment.
3. No automated rollback test evidence provided.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-02-23, or earlier on a material incident, change of control or contract renewal.
