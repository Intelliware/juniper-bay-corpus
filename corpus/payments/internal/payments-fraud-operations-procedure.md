---
title: "Fraud Case Investigation and Client Contact Procedure"
id: payments-fraud-operations-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Fraud Operations"
version: "2.1"
effective: 2026-07-01
review: 2027-07-01
summary: "How Fraud Operations investigates a reported or suspected fraud case, contacts the client, records the outcome and learns from it."
systems: [beacon, current, portside, notify, undertow]
policies: [fraud-mgmt-policy]
related: [payments-fraud-operations-overview, fraud-mgmt-policy, fraud-awareness, payments-real-time-payments-procedure]
---

# Fraud Case Investigation and Client Contact Procedure

## Purpose

This procedure sets out how Fraud Operations investigates a fraud case from first report or alert to closure. It covers payments fraud such as business email compromise, account takeover and invoice redirection, and the contact with the client that these cases need.

## Roles

- **Fraud Operations analyst:** opens and works the case.
- **Senior investigator:** takes complex or high-value cases and liaises with police.
- **Fraud Client Contact officer:** calls the client.
- **Head of Fraud Operations:** approves reimbursement and policy exceptions as allowed in the Fraud Risk Management Policy schedule.

## Steps

1. **Open the case.** Every report or alert that cannot be closed as a false alarm becomes a Beacon case with a case number. Record who reported it and when.
2. **Protect the account.** If the client's credentials may be compromised, ask Portside to lock access and ask Payments Operations to hold payments in flight. Do not release held payments to meet a cut-off.
3. **Contact the client** using a trusted number on file. Never use a number supplied in the suspicious message. Confirm which payments the client did and did not make.
4. **Collect evidence.** Capture payment records, login history, device data, beneficiary details and any message trail. Preserve evidence in the case.
5. **Contain.** If funds were sent, notify the receiving institution immediately and ask for a hold or return. For real-time payments, follow the *Real-Time Rail Mistaken Payment Return Request Procedure*.
6. **Assess liability.** Apply the principles in the *Fraud Risk Management Policy*. Authority to reimburse depends on the amount and the role; the limits are in the confidential schedule.
7. **Report.** Consider whether the activity must be reported as suspicious. Compliance and the AML Officer decide with the Fraud Operations lead; do not tip off the client or any suspect. Use Undertow referral where needed.
8. **Close the case.** Record loss, recovery, root cause and control gaps. Notify the client in writing.
9. **Feed back.** Tag the case with the control that failed or worked so that Fraud Strategy and Analytics can tune rules and models.

## Client communication

Be calm and factual. Do not blame the client, do not speculate about the person responsible, and do not promise a reimbursement outcome before the decision is made. Signal Flag alerts are used for confirmation only, never to request credentials.

## Controls and records

- No analyst may approve reimbursement of a case they investigated.
- Case notes are factual and complete, since they may be used by police or regulators.
- A monthly summary of case volumes, losses and ageing goes to the Payments Risk Committee.
