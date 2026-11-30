---
title: "Third-Party Risk Assessment: Tidewater Vendor"
id: third-party-assessment-01
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-03-19
review: 2027-02-19
summary: "Third-party risk assessment of the Tidewater vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [tidewater, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [tidewater-system-overview, tidewater-recovery-plan, tidewater-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Tidewater Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Tidewater (`tidewater`) |
| Vendor service | Vendor supplies the core deposit and account package that Juniper Bay Bank runs on the Bedrock mainframe, together with annual release engineering and a 24-hour support desk. |
| Criticality | Critical |
| Assessment date | 2026-03-19 |
| Due diligence score | 84 out of 100 |
| Estimated exit time | 36 months |
| Fourth parties identified | 7 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-02-19 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Tidewater vendor supplies the core deposit and account package that Juniper Bay Bank runs on the Bedrock mainframe, together with annual release engineering and a 24-hour support desk. Tidewater is the system of record for deposit balances, so a vendor failure or a withdrawal of support would affect every channel. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 84 out of 100. The vendor's independent assurance report for the last financial year was unqualified, with two exceptions on change management evidence that it has since remediated. Financial review showed a stable, profitable vendor with a long-dated customer base. On-site review of the vendor's development and release practices found good segregation of duties. The source code escrow agreement is current and was last verified in the first quarter.

## Concentration and exit risk

The deposit platform is the most deeply embedded of the vendor packages; the bank also relies on the same vendor for the retail lending add-on modules. The vendor has seven fourth parties, of which two (a hardware maintenance provider and a code-signing service) are rated material. Estimated exit time of 36 months covers a full replacement of the deposit platform and migration of every account, which is why the Mainframe Modernization programme treats exit as a strategic decision rather than a contractual one.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Two minor change management exceptions in the assurance report, remediated; verification due at the next review.
2. Contractual notice period for subcontractor changes is 90 days, below the expectation in the Third-Party Risk Management Policy for critical vendors.
3. Annual resilience test results from the vendor are shared in summary only; a detailed results review has been requested.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-02-19, or earlier on a material incident, change of control or contract renewal.
