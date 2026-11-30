---
title: "Interest and Fee Reversal Requests"
id: sop-card-interest-reversal
division: retail
classification: internal
doc_type: sop
owner: "Head of Card Services"
version: "1.5"
effective: 2026-04-13
review: 2027-04-13
summary: "Who may reverse which card and line of credit charges, the amount authorities by role, root-cause coding and quality review."
systems: [cardinal, keelson, chorus]
products: [credit-card, personal-loc]
policies: [fair-treatment, complaint-handling-policy]
refers_to: [card-interest-and-grace-period, card-interest-and-grace-period-parameters]
related: [sop-card-statement-and-interest-review, sop-complaint-handling, credit-card-operating-guide, personal-fee-guide]
---

# Interest and Fee Reversal Requests

## Purpose

Clients sometimes ask for interest or a fee to be refunded, and sometimes the Bank has made a mistake. This procedure gives staff clear authority limits, a consistent way to record why a reversal was made and a check that reversals are fair and not routine.

## Scope

Interest, annual fees, late payment fees and other service charges on personal credit cards in Cardinal, and interest and fees on personal lines of credit and loans in Keelson. Mortgage and deposit charges are covered elsewhere, and NSF and overdraft refunds follow *NSF and Overdraft Charge Application*.

## Roles

| Role | Responsibility |
|---|---|
| Contact Centre Agent | Reverses charges up to the agent authority |
| Senior Agent or Team Lead | Reverses up to the team lead authority |
| Card Operations Manager | Approves larger reversals and error remediations |
| Quality Analyst | Reviews reversals each week |
| Head of Card Services | Approves bulk or systemic remediation |

Amount authorities by role are set in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*, and are shown in the reversal screens; agents act only within the amount their role allows.

## Trigger and frequency

A client contacts the Bank about a charge, a complaint is logged, or a Bank error is found during statement review. The weekly quality review runs every Tuesday.

## Before you start

Authenticate the client. Open Cardinal or Keelson and find the charge. Review the account notes in Lighthouse-linked contact history in Chorus to see earlier reversals.

## Procedure

1. **Listen and classify.** Identify whether the request is goodwill (the Bank was right to charge), an error (the Bank was wrong), or a dispute about a feature or disclosure.
2. **Check eligibility.** For goodwill, check the account for previous reversals in the review period. A repeated request goes to the Team Lead.
3. **Select the charge.** In Cardinal select the charge line, or in Keelson the interest or fee posting. Confirm the amount and date.
4. **Pick the root cause code.** Choose one of the approved codes: client hardship, Bank error, system error, payment timing, disclosure, retention or goodwill. Do not use goodwill for an error.
5. **Reverse within authority.** If the amount is within your authority, post the reversal. The system records the user, code and amount.
6. **Escalate when over authority.** Send the request to the next role through the workflow queue, with a summary. The approver decides within one business day and records the reason.
7. **Reverse the knock-on effects.** If an error caused a late fee, reverse interest on that fee and any impact on the reported delinquency status; ask Credit Reporting to correct bureau data when the status was wrong.
8. **Tell the client.** Say what was reversed, when it will appear, and what, if anything, the client should do to avoid it next time.
9. **Log the contact.** Add notes in Chorus and the case record. A reversal made on a complaint is also logged as complaint resolution.
10. **Weekly quality review.** The Quality Analyst samples reversals by role and root cause, looking for misused codes, patterns by agent and repeat clients.

## Controls

- Posting limits by role enforced by Cardinal and Keelson.
- No self-service reversal on an account the user owns or on an employee or relative account; those go to the Operations Manager.
- Root cause trends are reviewed monthly by the Head of Card Services, and any cause that recurs is sent to its owner for a fix.

## Exceptions and escalation

Reversals above the manager authority, anything linked to a possible regulatory breach, and any bulk reversal are sent to the Head of Card Services. Suspected staff misuse is referred to Corporate Security and Human Resources.

## Records

The reversal posting, root cause code, approver and contact notes are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Within-authority reversals the same call; escalated requests answered within one business day. Measures: reversal volume and value by code, quality review error rate, repeat reversal rate.

## Related documents

*Credit Card Interest and Grace Period*; *Card Statement Cycle and Interest Charge Review*; *Complaint Handling and Escalation*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2025-10-06 | Root cause list simplified | Head of Card Services |
| 1.5 | 2026-04-13 | Added bureau correction step | Head of Card Services |
