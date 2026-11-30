---
title: "Third-Party Risk Assessment: Mooring Vendor"
id: third-party-assessment-14
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-10-01
review: 2027-04-01
summary: "Third-party risk assessment of the Mooring vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [mooring-idp, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [mooring-idp-system-overview, mooring-idp-recovery-plan, mooring-idp-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Mooring Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Mooring (`mooring-idp`) |
| Vendor service | Vendor provides client identity services: login, multi-factor authentication and session management for the mobile app, online banking and other client channels. |
| Criticality | Critical |
| Assessment date | 2026-10-01 |
| Due diligence score | 71 out of 100 |
| Estimated exit time | 23 months |
| Fourth parties identified | 5 |
| Residual risk rating | Elevated |
| Next full reassessment | 2027-04-01 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Mooring vendor provides client identity services: login, multi-factor authentication and session management for the mobile app, online banking and other client channels. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 71 out of 100. Assurance reports were current, but due diligence found elevated residual risk: the vendor had three security incidents in 24 months, each handled adequately but indicating pressure on engineering capacity. Penetration testing found two high-severity findings, both fixed within the contractual window. Financial strength was rated adequate.

## Concentration and exit risk

Client login is a gating dependency for all digital banking, and exit would affect every client. Five fourth parties include an SMS delivery provider and a device intelligence service. Estimated exit time of 23 months reflects client re-enrolment, credential migration and integration changes in each channel.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Three vendor security incidents within 24 months; trend monitoring required.
2. SMS delivery provider is a single point of failure for one-time passcodes.
3. Elevated rating until a second delivery provider is contracted.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Elevated**. Because the rating is elevated, the Chief Risk Officer reviewed the acceptance and the Head of Third-Party Risk Management will report progress to the Enterprise Risk Committee until the conditions are met. The next full reassessment is due 2027-04-01, or earlier on a material incident, change of control or contract renewal.
