---
title: "Third-Party Risk Onboarding and Due Diligence"
id: sop-third-party-onboarding
division: risk
classification: internal
doc_type: sop
owner: "Head of Third-Party Risk Management"
version: "3.3"
effective: 2026-05-18
review: 2027-05-18
summary: "How a new third party is assessed for inherent risk and criticality, due diligence is scaled to risk, contract clauses are set, approval is given and monitoring begins."
systems: [vendor-risk, procure]
policies: [third-party-risk-policy, procurement-policy]
related: [third-party-risk-policy, third-party-risk-policy-limits-schedule, osfi-b10-compliance-mapping, risk-third-party-risk-management-procedure, sop-supplier-payment-run]
---

# Third-Party Risk Onboarding and Due Diligence

## Purpose

Before a supplier, partner or service provider handles bank data, runs a bank process or becomes part of a service the bank's clients rely on, the bank must understand the risk it is taking and have the right protections in the contract. This procedure sets out how that happens, in line with OSFI Guideline B-10.

## Scope

All third parties engaged through Provisioner, including technology vendors, outsourced operations, professional services, intra-group providers and fourth parties named in a service chain. Purchases of goods with no data or service dependency use the short form in the *Procurement Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Business sponsor | Owns the relationship and completes the inherent risk questionnaire |
| Procurement category manager | Runs the sourcing process and negotiates terms |
| Third-party risk analyst | Rates risk and criticality, coordinates due diligence |
| Subject matter reviewers | Cyber security, privacy, resilience, financial, legal and compliance reviewers |
| Head of Third-Party Risk Management | Approves the risk assessment and signs off for high and critical providers |
| Technology and Cyber Risk Committee | Receives critical and high-risk onboarding summaries |

## Trigger and frequency

A procurement request in Provisioner that names a new third party, or a material change in scope for an existing one. Due diligence is refreshed at the interval fixed by the risk rating.

## Procedure

1. The sponsor opens the request in Provisioner, which creates the third party record in Convoy.
2. The sponsor completes the inherent risk questionnaire in Convoy: what the third party will do, which data it will touch, the volume of clients affected, the location of services and the effect of its failure.
3. Convoy calculates an inherent risk rating. The third-party risk analyst reviews the answers and may override with reasons.
4. The analyst assigns criticality by asking whether failure would disrupt a critical operation within the bank's tolerance for disruption, and records the answer.
5. The analyst issues the due diligence package for the rating. Low risk receives a basic check of identity, sanctions screening and financial standing; higher ratings add security assessment, privacy assessment, resilience and exit plans, subcontractor review and, for critical providers, onsite or virtual inspection.
6. Each reviewer assesses the vendor evidence and records findings in Convoy with a severity.
7. The analyst and the sponsor agree how each high finding will be fixed before go-live or accepted with compensating controls.
8. Procurement and Legal include the contract clauses required for the rating: audit and access rights, data location and handling, incident notification, subcontracting, business continuity and exit assistance, and regulator access.
9. The analyst writes the residual risk summary. For high and critical providers, the Head of Third-Party Risk Management approves it, and the summary goes to the Technology and Cyber Risk Committee.
10. Procurement releases the contract for signature once the risk approval is recorded in Convoy. No service starts before this.
11. The analyst sets the monitoring plan: review frequency, performance and security measures, and the contact for each.
12. The sponsor reviews performance at the planned dates, and the analyst refreshes due diligence and the risk rating when the review is due or an event occurs.

## Controls

- A purchase order cannot be raised in Provisioner without an approved risk status in Convoy.
- Sponsors cannot approve their own questionnaire answers.
- Register of critical providers reconciled each quarter to the inventory of services in the resilience tool.
- Contract clause checklist signed by Legal.

## Exceptions and escalation

An urgent engagement before due diligence is complete may proceed only with a time-limited waiver from the Head of Third-Party Risk Management, and for critical providers from the Chief Risk Officer. Waivers expire automatically and are reported monthly. A provider that refuses required clauses is escalated to the sponsor's executive.

## Records

Assessments, evidence, contract clause checklists and waivers are kept in Convoy under the *Records Management and Retention Policy*. Approval authorities and refresh intervals are in the *Third-Party Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Service levels and measures

Assessment turnaround by rating; critical providers with current diligence; open high findings past their date; waivers issued.

## Related documents

*Third-Party Risk Management Policy*; *Procurement Policy*; *Supplier Invoice Processing and Payment Run*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.2 | 2025-12-01 | Exit plan required for critical providers | Head of Third-Party Risk Management |
| 3.3 | 2026-05-18 | Waiver expiry automated in Convoy | Chief Risk Officer |
