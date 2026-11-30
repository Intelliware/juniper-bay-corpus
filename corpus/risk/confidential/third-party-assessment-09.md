---
title: "Third-Party Risk Assessment: Undertow Vendor"
id: third-party-assessment-09
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-07-23
review: 2027-05-23
summary: "Third-party risk assessment of the Undertow vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [undertow, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [undertow-system-overview, undertow-recovery-plan, undertow-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Undertow Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Undertow (`undertow`) |
| Vendor service | Vendor provides the AML transaction monitoring, case management and FINTRAC reporting package used by the Financial Intelligence Unit. |
| Criticality | High |
| Assessment date | 2026-07-23 |
| Due diligence score | 77 out of 100 |
| Estimated exit time | 19 months |
| Fourth parties identified | 5 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-05-23 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Undertow vendor provides the AML transaction monitoring, case management and FINTRAC reporting package used by the Financial Intelligence Unit. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 77 out of 100. Assurance coverage was current. The vendor's regulatory reporting module was tested against reporting formats, with no gaps. Delivery of scenario updates was slower than the contract target in two quarters. Financial strength was rated adequate, with a modest decline in the vendor's profit margins.

## Concentration and exit risk

Five fourth parties include a cloud host and a data enrichment provider. Case history and reports are held in the package, so exit requires migration of cases with evidence preserved to meet retention requirements. Estimated exit time of 19 months reflects both migration and re-validation of monitoring scenarios.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Scenario update delivery slower than contract target in two quarters.
2. Evidence attachment export limited to batches.
3. Vendor margins under pressure; financial monitoring moved to quarterly.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-05-23, or earlier on a material incident, change of control or contract renewal.
