---
title: "Client Risk Rating and Enhanced Due Diligence"
id: sop-client-risk-rating-and-edd
division: compliance
classification: internal
doc_type: sop
owner: "Chief Anti-Money Laundering Officer"
version: "4.0"
effective: 2026-06-15
review: 2027-06-15
summary: "How a client is risk rated at onboarding, when the rating is revisited, what enhanced measures apply to high-risk clients and how often files are reviewed."
systems: [kyc-hub, undertow]
policies: [aml-atf-policy, kyc-standard]
refers_to: [aml-customer-risk-rating, aml-customer-risk-rating-parameters]
related: [kyc-standard, aml-atf-policy, aml-atf-policy-limits-schedule, sop-pep-determination, sop-beneficial-ownership, pcmltfa-compliance-mapping]
---

# Client Risk Rating and Enhanced Due Diligence

## Purpose

Every client relationship carries some money laundering and terrorist financing risk. This procedure explains how that risk is rated when a client joins, how the rating is kept current, and what additional checks the bank performs when the risk is high.

## Scope

All personal, business, and wealth clients of the bank and its subsidiaries onboarded through branches, digital channels and relationship managers. The scoring method is in *AML Client Risk Rating*. The score at which a client becomes high risk, the review intervals and the authority to retain high-risk clients are in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule* and the parameter schedule for the methodology.

## Roles

| Role | Responsibility |
|---|---|
| Front-line advisor or relationship manager | Collects information and answers the risk questions |
| Onboarding analyst (Operations) | Checks documents and completes the file in Mariner KYC |
| AML Lead for the entity | Reviews high-risk files and approves enhanced measures |
| Enhanced due diligence analyst | Performs the extra checks and writes the assessment |
| Chief Anti-Money Laundering Officer | Approves retention of the highest-risk relationships |

## Trigger and frequency

At onboarding, at each periodic review set by the rating, and on any trigger event: an alert or suspicious transaction report, adverse media, a change of control, a new high-risk product or jurisdiction, or activity inconsistent with the profile.

## Procedure

1. The advisor identifies the client under the *Know Your Client Standard* and records occupation or business activity, residence, the products requested and the expected activity in Mariner KYC.
2. Mariner KYC calculates an initial rating from geography, product, channel, occupation, client type and behaviour factors, and applies override rules, for example a politically exposed person.
3. The onboarding analyst reviews the rating. A manual override upward is accepted without further approval. An override downward needs the AML Lead's written reason.
4. If the rating is high, the account stays in a restricted pending state until the enhanced measures are completed or the AML Lead authorizes limited activity.
5. The enhanced due diligence analyst confirms the source of funds and, for wealthy or complex clients, the source of wealth, with evidence the analyst has seen rather than the client's statement alone.
6. For business clients, the analyst confirms the nature of the business, the beneficial owners under *Beneficial Ownership Confirmation*, the expected volumes and key counterparties.
7. The analyst searches adverse media and screens the client and related parties in Breakwater.
8. The analyst documents the assessment: rationale, risks that remain, proposed monitoring and an opinion on whether to onboard.
9. The AML Lead approves, or refers to the Chief Anti-Money Laundering Officer where the schedule requires. The reason for the decision is recorded.
10. Mariner KYC sets the next review date from the rating. Undertow receives the high-risk flag so that monitoring uses stricter scenarios.
11. At each periodic review, the onboarding analyst refreshes identification, expected activity, ownership and screening, and recalculates the rating. High-risk reviews are completed by an enhanced due diligence analyst.
12. A rating change from a trigger event is completed promptly. The AML Lead is told when a client moves to high risk.
13. Where the client does not provide information, the file escalates to the AML Lead to consider restriction and then exit in line with the policy.

## Controls

- Overrides of the calculated rating are listed monthly for second-line review.
- Overdue periodic reviews reported by rating each month to the AML/ATF Oversight Committee.
- Sample reviews of high-risk files by Quality Assurance each quarter.
- Mariner KYC prevents high-risk onboarding to complete until an approval is recorded.

## Exceptions and escalation

A review that cannot be completed on time needs a deferral approved at the level in the schedule. Unusual activity found during a review is referred to the Financial Intelligence Unit at once. Disagreement between an AML Lead and the business over a rating goes to the Chief Anti-Money Laundering Officer.

## Records

Client identification and due diligence records are retained for at least the period required by the PCMLTFA after account closure, and under the *Records Management and Retention Policy*.

## Service levels and measures

Files onboarded with complete due diligence; overdue periodic reviews by rating; share of overrides; time to complete enhanced due diligence.

## Related documents

*Know Your Client Standard*; *AML Client Risk Rating: Parameter Schedule*; *PEP and HIO Determination and Approval*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.9 | 2025-10-20 | Trigger events listed | Chief Anti-Money Laundering Officer |
| 4.0 | 2026-06-15 | Pending state for high-risk onboarding | AML/ATF Oversight Committee |
