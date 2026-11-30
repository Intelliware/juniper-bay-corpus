---
title: "Third-Party Risk Assessment: Compass Vendor"
id: third-party-assessment-05
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-05-28
review: 2027-03-28
summary: "Third-party risk assessment of the Compass vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [compass, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [compass-system-overview, compass-recovery-plan, compass-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Compass Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Compass (`compass`) |
| Vendor service | Vendor provides the SaaS advisor desktop for Juniper Bay Wealth: client households, financial plans, suitability and know-your-client records, and portfolio views. |
| Criticality | High |
| Assessment date | 2026-05-28 |
| Due diligence score | 72 out of 100 |
| Estimated exit time | 13 months |
| Fourth parties identified | 6 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-03-28 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Compass vendor provides the SaaS advisor desktop for Juniper Bay Wealth: client households, financial plans, suitability and know-your-client records, and portfolio views. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 72 out of 100. Cloud hosting arrangements were reviewed under the Cloud Security and Adoption Standard. The vendor's security attestation was current, but data residency documentation showed that backups are stored in a second country within a region that requires notice under the Enterprise Privacy Policy. Financial strength was rated adequate; the vendor is a mid-sized firm.

## Concentration and exit risk

Six fourth parties include a hosting provider, an email delivery service and an analytics provider, with the hosting provider rated material. Estimated exit time of 13 months reflects the migration of client suitability records, which must retain history for regulatory retention purposes under the Records Management and Retention Policy.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Backup location documentation required by privacy review remained open at assessment date.
2. Analytics subprocessor not covered by the data processing addendum.
3. Support access to production data is not time-bound.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-03-28, or earlier on a material incident, change of control or contract renewal.
