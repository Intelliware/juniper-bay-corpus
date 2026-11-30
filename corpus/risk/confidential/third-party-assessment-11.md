---
title: "Third-Party Risk Assessment: Verity Vendor"
id: third-party-assessment-11
division: risk
classification: confidential:risk
doc_type: third-party-assessment
owner: "Head of Third-Party Risk Management"
version: "1.0"
effective: 2026-08-20
review: 2027-02-20
summary: "Third-party risk assessment of the Verity vendor: criticality, due diligence results, concentration and exit risk, findings and residual rating."
systems: [verity, vendor-risk]
policies: [third-party-risk-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [verity-system-overview, verity-recovery-plan, verity-runbook, risk-third-party-risk-management-overview, third-party-risk-policy]
---

# Third-Party Risk Assessment: Verity Vendor

## Assessment summary

| Item | Result |
|---|---|
| System | Verity (`verity`) |
| Vendor service | Vendor provides SaaS digital identity verification for online onboarding: document capture, biometric liveness and credit-bureau identity checks. |
| Criticality | High |
| Assessment date | 2026-08-20 |
| Due diligence score | 66 out of 100 |
| Estimated exit time | 11 months |
| Fourth parties identified | 4 |
| Residual risk rating | Elevated |
| Next full reassessment | 2027-02-20 |

This assessment was performed by Third-Party Risk Management under the Third-Party Risk Management Policy and recorded in Convoy. Assessment thresholds and the delegated authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*. The assessment supports the compliance mapping for OSFI Guideline B-10.

## Scope and criticality

The Verity vendor provides SaaS digital identity verification for online onboarding: document capture, biometric liveness and credit-bureau identity checks. The criticality tier is set from the business impact analysis for the services the vendor supports, including whether a critical operation under the Operational Resilience Framework depends on it.

## Due diligence results

Due diligence covered security, resilience, financial strength, privacy, regulatory compliance, subcontracting and contract terms. The result is a score of 66 out of 100. Due diligence was weaker than for other vendors. Biometric data handling raised privacy concerns on retention and cross-border processing. The vendor's liveness model performance varied across demographics in the sample test, which triggered fairness review under the Responsible AI Policy. Financial strength was rated adequate for a growth-stage firm.

## Concentration and exit risk

Onboarding conversion depends on this service, and the vendor integrates with bureau data providers (four fourth parties). Estimated exit time of 11 months is the shortest assessed because identity verification can be switched to an alternative provider, though conversion would fall during transition.

The exit plan is held in Convoy and was reviewed as part of this assessment. Exit planning follows the stressed and non-stressed exit scenarios in the Third-Party Risk Management Policy.

## Issues and findings

1. Biometric retention exceeds the bank's policy; vendor agreed to a 30-day deletion schedule but has not delivered it.
2. Fairness testing results require re-test.
3. Elevated rating pending delivery of the deletion schedule.

Each finding has an owner in the business or in Technology and Operations and a tracking record in Convoy, and open findings are reported to the Operational Risk Committee through the quarterly third-party dashboard.

## Rating and next steps

The residual risk rating is **Elevated**. Because the rating is elevated, the Chief Risk Officer reviewed the acceptance and the Head of Third-Party Risk Management will report progress to the Enterprise Risk Committee until the conditions are met. The next full reassessment is due 2027-02-20, or earlier on a material incident, change of control or contract renewal.
