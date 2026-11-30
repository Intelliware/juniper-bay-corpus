---
title: "Third-Party Risk Assessment: Beacon Vendor"
id: third-party-assessment-07
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-06-25
review: 2027-01-25
summary: "Third-party risk assessment of the Beacon vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [beacon, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [beacon-system-overview, beacon-recovery-plan, beacon-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Beacon Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Beacon (`beacon`) |
| Vendor service | Vendor provides the real-time fraud detection package covering cards, wires, EFT and real-time payments, including a machine learning scoring component updated by the vendor. |
| Criticality | High |
| Assessment date | 2026-06-25 |
| Due diligence score | 69 out of 100 |
| Estimated exit time | 16 months |
| Fourth parties identified | 4 |
| Residual risk rating | Elevated |
| Next full reassessment | 2027-01-25 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Beacon vendor provides the real-time fraud detection package covering cards, wires, EFT and real-time payments, including a machine learning scoring component updated by the vendor. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 69 out of 100. Assurance coverage was adequate, but the machine learning component raised a model governance gap: the vendor updates models without the bank's approval window. Due diligence required the vendor to give notice and documentation before releases, and a Model Risk Committee decision classified the component as Tier 1. Financial position was sound.

## Concentration and exit risk

Fraud detection depends on the vendor's consortium data, which cannot be replicated in-house. Four fourth parties supply data and hosting. Estimated exit time of 16 months is affected by the need to rebuild rules and retrain models; the Fraud Rules Committee owns the interim mitigation of keeping a rules-only fallback.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Vendor-initiated model updates without bank approval; contract amendment under negotiation.
2. Rule change audit logs not exportable in full.
3. Elevated residual rating until the contract amendment is signed.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Elevated**. Because the rating is elevated, the Chief Risk Officer reviewed the acceptance and the Head of Third-Party Risk Management will report progress to the Enterprise Risk Committee until the conditions are met. The next full reassessment is due 2027-01-25, or earlier on a material incident, change of control or contract renewal.
