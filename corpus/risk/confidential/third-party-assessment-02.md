---
title: "Third-Party Risk Assessment: Cardinal Vendor"
id: third-party-assessment-02
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-04-02
review: 2027-03-02
summary: "Third-party risk assessment of the Cardinal vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [cardinal, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [cardinal-system-overview, cardinal-recovery-plan, cardinal-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Cardinal Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Cardinal (`cardinal`) |
| Vendor service | Vendor provides the credit card issuing and account management package, including statement production, interest calculation and the interface to the authorization switch. |
| Criticality | Critical |
| Assessment date | 2026-04-02 |
| Due diligence score | 79 out of 100 |
| Estimated exit time | 24 months |
| Fourth parties identified | 5 |
| Residual risk rating | Moderate |
| Next full reassessment | 2027-03-02 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Cardinal vendor provides the credit card issuing and account management package, including statement production, interest calculation and the interface to the authorization switch. It supports every personal and business card account. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 79 out of 100. The independent assurance report was unqualified. Payment card data security attestation was current. Financial review identified rising investment in the product after a recent ownership change at the vendor's parent, which is positive but means the product roadmap needs monitoring. Penetration testing of the vendor's hosted support portal found no critical findings.

## Concentration and exit risk

Card processing is concentrated between this vendor and the card networks, and the vendor also supplies the rewards ledger interface. Five fourth parties support statement printing, tokenization and fraud scoring data. Estimated exit time of 24 months is driven by the migration of card accounts, the re-issuance of cards to clients and the reconnection of the authorization interface to Switchyard.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Ownership change at the vendor's parent in the last twelve months; the contract's change-of-control clause was reviewed and found adequate.
2. Statement printing fourth party lacks a tested disaster recovery arrangement.
3. Rewards ledger interface documentation incomplete.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Moderate**. The vendor is accepted within appetite on the stated conditions, with ongoing monitoring through Convoy between assessments. The next full reassessment is due 2027-03-02, or earlier on a material incident, change of control or contract renewal.
