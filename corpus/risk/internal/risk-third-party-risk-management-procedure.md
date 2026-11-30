---
title: "Third-Party Onboarding Due Diligence and Criticality Assessment Procedure"
id: risk-third-party-risk-management-procedure
division: risk
classification: internal
doc_type: procedure
owner: "Head of Third-Party Risk Management"
version: "3.0"
effective: 2026-06-15
review: 2027-06-15
summary: "How a new third party is assessed, rated for criticality and approved before contract, and how reassessment is triggered."
systems: [vendor-risk, procure, legal-matters, oprisk-grc]
policies: [third-party-risk-policy, procurement-policy, cloud-standard, info-security-policy]
refers_to: [third-party-risk-policy-limits-schedule]
related: [risk-third-party-risk-management-overview, osfi-b10-compliance-mapping, third-party-risk-policy, risk-operational-risk-procedure]
---

# Third-Party Onboarding Due Diligence and Criticality Assessment Procedure

## Purpose and scope

This procedure sets out how Juniper Bay assesses a prospective third party before contract, assigns a criticality tier and decides the depth of due diligence. It applies to every supplier, including those supplying vendor package systems and software as a service, intragroup providers and outsourcing arrangements. The thresholds that determine criticality, due diligence depth and the authority to accept residual risk are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Business owner | Sponsors the engagement and owns the relationship |
| Procurement and Strategic Sourcing | Runs the sourcing event and contracting |
| TPRM relationship manager | Guides the business and reviews the assessment |
| TPRM assessor | Performs due diligence |
| Specialists | Security (Cyber Security), privacy (Privacy Office), resilience (Technology Resilience), legal (Legal) and financial (Finance) review |
| Head of Third-Party Risk Management | Approves ratings; escalates |

## Steps

1. **Raise the request.** The business owner raises a sourcing request in Provisioner with the service description, data involved, systems touched and the business impact if the service failed.
2. **Pre-screen.** The TPRM relationship manager performs an inherent risk screen in Convoy based on data sensitivity, dependency, substitutability, cloud use, subcontracting and geography, and assigns a provisional criticality tier.
3. **Select due diligence depth.** The tier determines the questionnaire and evidence: a short form for low-risk providers; a full questionnaire with independent assurance reports for higher tiers; on-site or virtual review for critical providers.
4. **Collect evidence.** The vendor completes the questionnaire in Convoy's vendor portal. The assessor reviews assurance reports, security and privacy documentation, financial statements, business continuity and exit information, and the list of fourth parties.
5. **Specialist review.** Cyber Security, the Privacy Office, Technology Resilience, Legal and Finance review their areas and record findings.
6. **Score and rate.** The assessor scores results, records concentration and exit considerations and proposes a residual risk rating.
7. **Decide.** The business owner and TPRM agree conditions. Acceptance of residual risk is at the level set by the schedule; elevated risk goes to the Chief Risk Officer.
8. **Contract.** Legal and Procurement include the required clauses (audit, incident notice, subcontracting, data location, exit support, regulator access).
9. **Activate monitoring.** TPRM sets the reassessment date and loads the vendor into continuous monitoring.
10. **Reassess.** Reassessment occurs at the interval for the tier or sooner on an incident, change of control, material service change or adverse monitoring signal.

## Controls

- No contract is signed for a critical vendor without a completed assessment.
- Quarterly reconciliation of the contract register to Convoy to find unassessed vendors.
- Independent sampling of assessments by TPRM Policy and Governance.

## Records

Assessments, evidence and decisions are retained in Convoy under the Records Management and Retention Policy.
