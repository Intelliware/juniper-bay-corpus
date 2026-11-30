---
title: "Third-Party Risk Assessment: Current Vendor"
id: third-party-assessment-06
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-06-11
review: 2027-04-11
summary: "Third-party risk assessment of the Current vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [current, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [current-system-overview, current-recovery-plan, current-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Current Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Current (`current`) |
| Vendor service | Vendor provides the payments hub package: ISO 20022 message processing, routing and orchestration for wires, Lynx, EFT, real-time payments and bill payments for Juniper Bay Payments and the bank. |
| Criticality | Critical |
| Assessment date | 2026-06-11 |
| Due diligence score | 88 out of 100 |
| Estimated exit time | 30 months |
| Fourth parties identified | 8 |
| Residual risk rating | Low to moderate |
| Next full reassessment | 2027-04-11 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Current vendor provides the payments hub package: ISO 20022 message processing, routing and orchestration for wires, Lynx, EFT, real-time payments and bill payments for Juniper Bay Payments and the bank. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 88 out of 100. This was the most thorough assessment of the year. The vendor holds current independent assurance reports, runs annual disaster recovery exercises with client participation, and meets Payments Canada participant technical expectations. Financial analysis showed a healthy vendor with regulatory-driven roadmap investment. On-site review of operations found strong controls.

## Concentration and exit risk

The vendor has eight fourth parties, including a messaging network provider and two cloud infrastructure providers; two are rated material. Payments are a critical operation under the Operational Resilience Framework. Estimated exit time of 30 months reflects replacement of the hub, reconnection of every payment rail and parallel running through a regulatory cutover.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. The messaging network provider is a single point of dependency; an alternate path is under study through the Operational Resilience (E-21) Programme.
2. Contractual recovery commitments for incidents are stated in business hours, not 24 hours.
3. Quarterly vulnerability scan results arrive late.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Low to moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-04-11, or earlier on a material incident, change of control or contract renewal.
