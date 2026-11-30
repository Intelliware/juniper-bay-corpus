---
title: "Third-Party Risk Assessment: Fathom Vendor"
id: third-party-assessment-04
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-05-14
review: 2027-04-14
summary: "Third-party risk assessment of the Fathom vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [fathom, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [fathom-system-overview, fathom-recovery-plan, fathom-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Fathom Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Fathom (`fathom`) |
| Vendor service | Vendor provides the commercial loan origination and adjudication package used by Business and Commercial Banking and by Wholesale Credit Risk for credit applications, risk rating and approval routing. |
| Criticality | High |
| Assessment date | 2026-05-14 |
| Due diligence score | 81 out of 100 |
| Estimated exit time | 22 months |
| Fourth parties identified | 3 |
| Residual risk rating | Low to moderate |
| Next full reassessment | 2027-04-14 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Fathom vendor provides the commercial loan origination and adjudication package used by Business and Commercial Banking and by Wholesale Credit Risk for credit applications, risk rating and approval routing. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 81 out of 100. The independent assurance report was unqualified with no exceptions. Due diligence found well-governed release processes and a responsive support model. The vendor's financial position is sound and its customer base is concentrated in the banking sector, which is a modest concentration observation. The integration with RiskRate was tested during due diligence.

## Concentration and exit risk

The vendor has three fourth parties, none rated material. Commercial credit documents and approvals live in Fathom, so exit would require migration of approval history and re-establishment of the audit trail. Estimated exit time of 22 months is supported by the vendor's data export capability, tested during the assessment.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Approval history export tested successfully for 2 of 3 sample years; the third requires a vendor fix.
2. Role-based access recertification reports are manual.
3. Vendor lacks a documented policy on AI features in future releases.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Low to moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-04-14, or earlier on a material incident, change of control or contract renewal.
