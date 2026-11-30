---
title: "Third-Party Risk Assessment: Lighthouse Vendor"
id: third-party-assessment-10
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-08-06
review: 2027-06-06
summary: "Third-party risk assessment of the Lighthouse vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [lighthouse, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [lighthouse-system-overview, lighthouse-recovery-plan, lighthouse-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Lighthouse Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Lighthouse (`lighthouse`) |
| Vendor service | Vendor provides the SaaS customer relationship management platform and 360-degree client view used by branches, the contact centre and advisors. |
| Criticality | High |
| Assessment date | 2026-08-06 |
| Due diligence score | 74 out of 100 |
| Estimated exit time | 15 months |
| Fourth parties identified | 9 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-06-06 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Lighthouse vendor provides the SaaS customer relationship management platform and 360-degree client view used by branches, the contact centre and advisors. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 74 out of 100. Security attestation and a penetration test summary were reviewed. The vendor handles a very large volume of personal information and its privacy controls were examined by the Privacy Office, which found good access logging but limited data minimization settings. Financial strength was rated strong because the vendor is part of a large software group.

## Concentration and exit risk

The vendor has nine fourth parties, the largest number among assessed vendors, including infrastructure, messaging and analytics providers; three are rated material. Estimated exit time of 15 months is moderate because client data is held in a well-structured form, but each channel integration must be rebuilt.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Nine fourth parties complicate mapping of data flows; a data flow diagram was requested.
2. Data minimization options not enabled by default.
3. A May outage at the vendor required manual workarounds in branches and the contact centre.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-06-06, or earlier on a material incident, change of control or contract renewal.
