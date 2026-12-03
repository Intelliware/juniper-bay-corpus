---
title: "Payment Fraud Alert Triage"
id: sop-fraud-alert-triage
division: payments
classification: "confidential:payments"
doc_type: sop
owner: "Head of Fraud Operations"
version: "2.3"
effective: 2026-08-03
review: 2027-08-03
summary: "How Fraud Operations works Beacon alert queues, contacts clients, confirms or clears payments, blocks cards and attempts recovery, with the response times it must meet."
systems: [beacon, notify, chorus]
policies: [fraud-mgmt-policy]
refers_to: [payment-fraud-scoring, payment-fraud-scoring-parameters, fraud-mgmt-policy-limits-schedule]
related: [sop-real-time-rail-operations, sop-mule-account-investigation, fraud-mgmt-policy, payments-fraud-operations-procedure, sop-wire-recall-and-investigation]
---

# Payment Fraud Alert Triage

## Purpose

This procedure tells fraud analysts how to work the alerts Beacon raises on card, wire, EFT, e-transfer and Real-Time Rail payments. It fixes the response times for each queue, the client contact routine, who may release a held payment and how fast the receiving bank must be told. It states Fraud Operations' own thresholds; the score bands that route alerts are in *Payment Fraud Scoring and Decisioning: Parameter Schedule*.

## Scope

Alerts that Beacon holds or flags in real time. Post-event investigations are covered by *Fraud Case Investigation and Client Contact Procedure*. Mule accounts are covered by *Money Mule Account Detection and Exit*.

## Roles

| Role | Responsibility |
|---|---|
| Fraud analyst | Works alerts in a queue, contacts clients, decides to confirm or clear |
| Fraud team lead | Owns queue health, approves larger releases, handles overrides |
| Senior investigator | Takes complex or organised cases, contacts the police |
| Fraud Client Contact officer | Makes client calls where analysts are saturated |
| Head of Fraud Operations | Final authority above team lead limits |

## Trigger and frequency

Continuous, every day. Beacon sorts alerts into queues by score band: the highest band is the real-time hold queue, the next the wire and e-transfer hold queue, and lower bands are step-up and monitoring queues.

## Before you start

Beacon queue access, Chorus softphone, Signal Flag templates and the client's trusted contact numbers in Lighthouse. Never use a number supplied in a message or by the payer on the alert.

## Procedure

1. **Pick up the alert.** Work the real-time hold queue first, then the wire and e-transfer queue, then the rest. A held Real-Time Rail alert must be first touched within 9 minutes and decided within 22 minutes of the hold. A held e-transfer must be decided within 45 minutes of the hold, and a held wire within 60 minutes of entering the queue in business hours. The decision times are set in the *Payment Fraud Scoring and Decisioning: Parameter Schedule*; the first-touch time is this procedure's.
2. **Read the signals.** Review score drivers, beneficiary age, device and login history, the client's 90-day pattern and any prior alerts on the beneficiary.
3. **Contact the client.** Call a trusted number through Chorus. Make three attempts at least 11 minutes apart. Send a Signal Flag message asking the client to call the bank after the first attempt; never include a link or ask for credentials.
4. **Decide.** If the client confirms the payment, release it and note the confirmation. If the client denies it, or is not reached within 91 minutes of the first attempt, decline the payment and leave a protective block on the profile. For an unresolved alert on a payment that cannot be recalled, the decision is to decline.
5. **Apply the release authority.** An analyst may release a held payment up to CAD 22,750 on client confirmation. A team lead may release up to CAD 148,000. Above that the Head of Fraud Operations decides. Releases against a client denial are never permitted.
6. **Block cards.** For confirmed card fraud, block the card in Beacon at once, order a reissue and update the client's wallets and scheduled payments, as agreed with the client.
7. **Start recovery.** For a confirmed fraudulent payment already sent, notify the receiving institution within 38 minutes of confirmation, and open a recall in Current for wires. For Real-Time Rail payments, use the mistaken-payment return request procedure, noting that recovery is not assured.
8. **Record and feed back.** Close the alert in Beacon with the outcome and the rule or model feature that fired, so Fraud Strategy and Analytics can tune thresholds.

## Controls

A team lead reviews a sample of cleared alerts daily; every release above the analyst limit is logged with the second approver; override of a Beacon decline requires a recorded reason. The queue ageing report is reviewed twice per shift.

## Exceptions and escalation

An alert that will breach its response time is escalated to the team lead before it breaches. Repeated breaches in a shift go to the Head of Fraud Operations. A suspected insider or a pattern across clients goes to the senior investigator and the AML Officer.

## Records

Alert history, call notes and recordings are kept under the *Records Management and Retention Policy*; no case note may hold a full card number or a credential.

## Service levels and measures

Response times in step 1, hold-to-decision time, false positive ratio, recovery rate and the share of releases later found fraudulent. Reported monthly to the Payments Risk Committee. Reimbursement authority is in *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Related documents

*Real-Time Rail 24/7 Operations*, *Wire Recalls, Returns and Investigations*, *Fraud Risk Management Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2026-02-23 | Added Real-Time Rail response times | Head of Fraud Operations |
| 2.3 | 2026-08-03 | Revised release authority; decision times aligned with the parameter schedule of 2026-07-01 | Head of Fraud Operations |
