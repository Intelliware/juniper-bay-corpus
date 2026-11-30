---
title: "Third-Party Risk Assessment: Lifeline Vendor"
id: third-party-assessment-15
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-10-15
review: 2027-07-15
summary: "Third-party risk assessment of the Lifeline vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [lifeline, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [lifeline-system-overview, lifeline-recovery-plan, lifeline-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Lifeline Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Lifeline (`lifeline`) |
| Vendor service | Vendor provides SaaS insurance policy administration for life, health and travel products sold by Juniper Bay Insurance Company. |
| Criticality | High |
| Assessment date | 2026-10-15 |
| Due diligence score | 73 out of 100 |
| Estimated exit time | 26 months |
| Fourth parties identified | 4 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-07-15 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Lifeline vendor provides SaaS insurance policy administration for life, health and travel products sold by Juniper Bay Insurance Company. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 73 out of 100. The vendor's assurance reports and regulatory attestation were reviewed together with the Insurance division's compliance team. Controls over policyholder data were adequate. The vendor's financial position was sound. Integration with Soundings for actuarial valuation was tested during diligence.

## Concentration and exit risk

Policy records must be retained for decades, which makes exit complex. Four fourth parties provide hosting, document generation and payment processing. Estimated exit time of 26 months reflects migration of in-force policies and the reconciliation of reserves with the actuarial platform.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Document generation subprocessor not in the vendor's published subprocessor list.
2. Disaster recovery test evidence older than 12 months.
3. Policy data export format lacks a published schema.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-07-15, or earlier on a material incident, change of control or contract renewal.
