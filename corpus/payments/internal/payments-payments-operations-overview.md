---
title: "Payments Operations: Unit Overview"
id: payments-payments-operations-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Payments Operations"
version: "1.6"
effective: 2026-04-01
review: 2027-04-01
summary: "What the Payments Operations unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [current, beacon, breakwater, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway, anchor]
related: [payments-payments-operations-procedure, payments-operating-model, payments-risk-policy, payments-risk-committee-terms-of-reference]
---

# Payments Operations: Unit Overview

## Mandate

Payments Operations is the operations centre of Juniper Bay Payments. It watches every payment flow, approves the release of held payments, repairs exceptions, runs incident response and reconciles the ledger to the clearing and settlement systems. It is staffed around the clock because the Real-Time Rail never closes and wires and Lynx have extended windows.

## Services

- **24/7 monitoring** of volumes, queues, gateways and rail connectivity.
- **Release approval** of held payments according to the approval limits, with four-eyes control.
- **Exception handling** for payments that fail validation, are stuck or are returned.
- **Incident management**, including the incident commander role, communication and post-incident reviews.
- **Reconciliation** of payments to the clearing systems, to Anchor and to client accounts in Tidewater.
- **Operational reporting** of volumes, service levels and incidents to the Payments Risk Committee.

## Teams

| Team | Role |
|---|---|
| Monitoring and Control | Watches dashboards and alerts, and starts incidents |
| Release and Approvals | Shift leads and analysts who review and release held payments |
| Exceptions | Fixes stuck or failed payments |
| Reconciliation | Daily and intraday reconciliation of rails, ledger and accounts |
| Incident and Continuity | Runs incident response, continuity tests and reviews |

## Key processes

1. **Monitor.** Monitoring and Control watches each rail for volume and delay patterns and the review queues of Fraud Operations and Sanctions Screening Operations.
2. **Approve.** Held payments need approvers according to their value. The person who creates or repairs a payment can never approve its release. The approval limits are confidential and are in the *High-Value Payment Approval Limits* document.
3. **Respond.** The *Payment Incident Runbook* sets roles, severity levels and communication.
4. **Reconcile.** Reconciliation ties out each day's messages, settlement positions and ledger postings. Breaks are investigated until cleared.
5. **Report.** Daily operations call, monthly service report and quarterly business review inputs.

## Limits and risk

Client exposure limits, delegations and service objectives are in *Payments Risk Policy: Limits and Delegated Authorities Schedule*. Payments Operations reports breaches to the Payments Risk Committee.

## Service levels

Release approvals are reviewed within the same business day for payments received before cut-off. Incident declaration follows the severity definitions in the runbook, and a post-incident review is held within five business days.

## Contacts

The shift lead on duty is the first contact for any payment issue and the Head of Payments Operations is the escalation point. Incidents are reported through the Payments Operations bridge line.
