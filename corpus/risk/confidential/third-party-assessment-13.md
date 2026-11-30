---
title: "Third-Party Risk Assessment: Helm Vendor"
id: third-party-assessment-13
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-09-17
review: 2027-07-17
summary: "Third-party risk assessment of the Helm vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [helm-iam, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [helm-iam-system-overview, helm-iam-recovery-plan, helm-iam-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Helm Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Helm (`helm-iam`) |
| Vendor service | Vendor provides workforce identity and access management: single sign-on, access requests and certifications for all Juniper Bay employees and contractors. |
| Criticality | Critical |
| Assessment date | 2026-09-17 |
| Due diligence score | 80 out of 100 |
| Estimated exit time | 17 months |
| Fourth parties identified | 3 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-07-17 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Helm vendor provides workforce identity and access management: single sign-on, access requests and certifications for all Juniper Bay employees and contractors. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 80 out of 100. Security controls were reviewed in depth because the platform is a privileged control point. The vendor's assurance reports were current and a red team report was shared. Financial analysis was positive. One notable weakness is the vendor's support personnel's access to bank tenants, which was not logged in a form the bank can review.

## Concentration and exit risk

Authentication to every internal system flows through Helm, so a vendor outage could block access to the Operations Centres. Three fourth parties support hosting and multi-factor delivery. Estimated exit time of 17 months is driven by application integration changes across hundreds of systems.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Vendor support access logs not provided to the bank.
2. Break-glass procedure tested only once in the last year.
3. Recertification campaign reporting incomplete for contractors.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-07-17, or earlier on a material incident, change of control or contract renewal.
