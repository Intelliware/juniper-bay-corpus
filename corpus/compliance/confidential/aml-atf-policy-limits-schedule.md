---
title: "Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule"
id: aml-atf-policy-limits-schedule
division: compliance
classification: "confidential:compliance"
doc_type: limits-schedule
owner: "Board of Directors"
version: "3.0"
effective: 2026-06-01
review: 2027-06-01
summary: "Confidential limits, monitoring scenario thresholds and delegated authorities under the Enterprise AML/ATF and Sanctions Policy."
systems: [undertow, kyc-hub, breakwater]
policies: [aml-atf-policy, kyc-standard]
committees: [aml-committee]
refers_to: [aml-atf-policy]
related: [aml-atf-policy, kyc-standard, aml-committee-terms-of-reference, aml-committee-minutes-2026-05, compliance-anti-money-laundering-and-anti-terrorist-financing-procedure]
---

# Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule

## Purpose

This schedule holds the numeric limits, monitoring scenario thresholds and delegated authorities referred to in the *Enterprise AML/ATF and Sanctions Policy*. It is confidential because disclosure of detection parameters would help someone design around them. Sanctions screening scores are held by Payments in the Sanctions Screening Tuning schedule and are not repeated here. This version took effect on 1 June 2026, after the AML/ATF Oversight Committee approved the structuring threshold change at its May meeting.

## Transaction monitoring scenario thresholds (Undertow)

| Scenario | Threshold that raises an alert |
|---|---|
| Structuring of cash deposits | Cash deposits of CAD 8,570 or more combined over 4 consecutive business days across a client's accounts (previously CAD 9,300) |
| Rapid movement of funds | A credit followed by debits equal to 87 percent of the credited amount within 52 hours |
| International wire velocity | More than 14 international wires in a rolling 30 days on a personal account |
| Higher-risk jurisdiction exposure | CAD 24,500 or more to or from higher-risk jurisdictions in a rolling 30 days |
| Dormant account reactivation | Reactivation after 18 months followed by activity above the client's profile |

## Client risk rating

Mariner KYC assigns a score from 0 to 100. A score of 68 or above rates the client high risk and triggers enhanced due diligence. Rating bands for low and medium are held in the model documentation owned by the Head of Anti-Money Laundering and Anti-Terrorist Financing.

## Tuning and quality assurance

- The Financial Intelligence Unit samples 2.3 percent of transactions that did not alert each month ("below-the-line sampling") and reports misses to the committee.
- Lowering any scenario threshold, which makes it more sensitive, needs the Head of Anti-Money Laundering and Anti-Terrorist Financing. Raising a threshold by any amount, or lowering one by more than 12 percent in a single change, needs the AML/ATF Oversight Committee.
- Every threshold change is tested on twelve months of history before release, and the result is filed with the change record.

## Delegated authorities

| Decision | Authority |
|---|---|
| Retain or onboard a high-risk client with expected annual activity up to CAD 1,640,000 | Subsidiary AML Lead |
| Same decision above CAD 1,640,000, and every politically exposed person or head of an international organization | Chief Anti-Money Laundering Officer |
| Defer a periodic KYC review for up to 75 days | Head of Anti-Money Laundering and Anti-Terrorist Financing |
| Defer beyond 75 days | AML/ATF Oversight Committee |
| Exit a client relationship for AML reasons | Chief Anti-Money Laundering Officer |
| Decide to file a suspicious transaction report | Chief Anti-Money Laundering Officer, or a named delegate in the Financial Intelligence Unit |

## Review

The Board of Directors approves this schedule. The Chief Anti-Money Laundering Officer reviews it every year and after any material change in the enterprise risk assessment.
