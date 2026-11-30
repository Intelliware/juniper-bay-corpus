---
title: "Money Mule Account Detection and Exit"
id: sop-mule-account-investigation
division: payments
classification: "confidential:payments"
doc_type: sop
owner: "Head of Fraud Operations"
version: "1.3"
effective: 2026-07-06
review: 2027-07-06
summary: "How Fraud Operations detects money mule accounts, restricts them, preserves victim funds, refers them to AML investigations and exits the relationship."
systems: [beacon, undertow, tidewater]
policies: [fraud-mgmt-policy, aml-atf-policy]
refers_to: [payment-fraud-scoring, payment-fraud-scoring-parameters, transaction-monitoring-scoring, transaction-monitoring-scoring-parameters, sop-fraud-alert-triage]
related: [sop-scam-reimbursement, payments-fraud-operations-procedure, fraud-mgmt-policy, aml-atf-policy, compliance-financial-intelligence-unit-overview]
---

# Money Mule Account Detection and Exit

## Purpose

A money mule account receives funds taken from victims of fraud and scams and moves them on. This procedure sets out the indicators Fraud Operations uses, the thresholds at which an account is restricted, how victim funds are protected, how the case reaches AML investigations, and how the account is exited without tipping the holder off. Beacon's mule scores and Undertow's scenario scores are set in their parameter schedules; the thresholds below are Fraud Operations' own.

## Scope

Personal and small-business accounts held at Juniper Bay Bank, whether the holder is complicit or an unwitting recruit. Accounts at other institutions are outside the procedure.

## Roles

| Role | Responsibility |
|---|---|
| Mule detection analyst | Reviews Beacon mule alerts and builds the indicator list |
| Fraud team lead | Approves restriction and victim fund holds |
| Financial Intelligence Unit investigator | Takes the Undertow referral and decides on reporting |
| Retail relationship exit team | Delivers the exit decision after clearance |
| Head of Fraud Operations | Approves exit and unusual exceptions |

## Trigger and frequency

A Beacon mule alert, an inbound report of a scam payment credited to our account, or a request from another bank. Alerts are worked daily.

## Before you start

You need the Beacon mule queue, Tidewater account history and the Undertow referral form. Do not call the account holder before the Financial Intelligence Unit has been told.

## Procedure

1. **Assess indicators.** Score the account against the indicator list: new account with no salary credit, credits from multiple unrelated payers, rapid forwarding, device shared with other profiles, address or phone reused, inbound reports from other banks, and cash withdrawals at ATMs after credit.
2. **Apply the restriction rule.** Restrict the account when it shows 4 or more mule indicators, or when it receives six or more credits from first-time payers totalling CAD 9,350 within 72 hours, or when it forwards at least 85 percent of inbound value within 24 hours. The team lead approves each restriction; the analyst applies it in Tidewater, blocking debits but not credits.
3. **Preserve victim funds.** Funds believed to belong to a victim are held in the account for up to 9 business days while the sending institution's recall request or a police order is awaited. After the hold ends without a request, release only on the Head of Fraud Operations' decision.
4. **Raise the referral.** Open the Undertow case within 27 hours of restriction, attaching the indicator list, victim reports and transaction history, so the Financial Intelligence Unit can assess a suspicious transaction report.
5. **Wait for clearance.** Do not contact the holder about the restriction beyond a neutral message that the account is under review until the Financial Intelligence Unit confirms that no tipping-off risk remains.
6. **Decide exit.** If the holder is complicit, exit is mandatory. If the holder appears to be a recruit, the team lead may offer education and a monitored account with the Head of Fraud Operations' approval.
7. **Exit.** After clearance, the exit team sends the exit notice of 17 days, returns the remaining balance by cheque to the holder, and records the closure in Tidewater and Lighthouse.
8. **Share intelligence.** Add device, phone and beneficiary identifiers to the shared mule watch in Beacon.

## Controls

Restriction needs a second person; weekly list of restricted accounts older than 30 days; quarterly review of false restrictions and of cases where the holder complained.

## Exceptions and escalation

A holder who complains, a court order, a hold that outlasts the 9-business-day window or a Financial Intelligence Unit objection to exit goes to the Head of Fraud Operations and the Chief Anti-Money Laundering Officer.

## Records

Case files, indicator lists and referral records are retained under the *Records Management and Retention Policy* for at least the period required by FINTRAC record-keeping rules.

## Service levels and measures

Referral timing, restriction-to-exit time, victim funds returned, accounts restricted in error. Reported to the Payments Risk Committee quarterly.

## Related documents

*Authorized Push Payment Scam Claims*, *Payment Fraud Alert Triage*, *Enterprise AML/ATF and Sanctions Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.2 | 2026-01-19 | Victim fund hold added | Head of Fraud Operations |
| 1.3 | 2026-07-06 | Restriction thresholds revised | Head of Fraud Operations |
