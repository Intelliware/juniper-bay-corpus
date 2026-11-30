---
title: "Payments Incident Review: Beacon Rule Deployment Wire Hold Surge"
id: payments-incident-review-05
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-09-10
summary: "Post-incident review of the August 2026 Beacon rule deployment that placed thousands of legitimate wires into manual fraud review."
systems: [beacon, current, portside, notify]
related: [payments-quarterly-review-fy2026-q4, fraud-model-refresh-status-report, payments-fraud-operations-overview, payments-fraud-operations-procedure]
---

# Payments Incident Review: Beacon Rule Deployment Wire Hold Surge

## Summary

On 20 August 2026 a rule change in Beacon intended for first-time wire beneficiaries held 3,140 wires for manual review between 11:30 and 13:05, about ten times the normal rate. The rule threshold was entered in cents instead of dollars. 61 wires missed the same-day cut-off before the change was rolled back. The incident was Severity 2.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 11:30 | Rule change deployed to production |
| 11:42 | Fraud Operations review queue begins to climb |
| 12:10 | Queue alert fires; Fraud Operations analyst raises a ticket |
| 12:35 | Severity 2 declared |
| 12:50 | Head of Fraud Operations authorizes rollback |
| 13:05 | Rule disabled; new holds stop |
| 15:50 | Backlog cleared with reinforcement from Payments Operations |

## Client impact

3,140 wires were held, and 61 missed the 4:00 p.m. domestic or 2:00 p.m. international cut-off and settled on the next business day. Twenty-two clients contacted their relationship managers. Signal Flag sent 1,170 automatic "payment under review" notifications that increased calls to client support.

## Root cause

The rule was edited directly in the production rule console by a single user. There was no second reviewer and no test against recent traffic. The console accepted the value without a unit check. The Fraud Rules Committee approves changes at its quarterly meeting, but the emergency path used to deploy this one had no maker-checker control.

## What went well

- The queue alert and the Head of Fraud Operations' rollback decision were quick.
- Reviewers handled the backlog without relaxing the manual review standards; no held wire was released without the required two approvers.

## What did not go well

- Seven reviewers were pulled from other queues, delaying card case work.
- The client notification wording was alarming.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add maker-checker approval to all production rule changes in Beacon | Head of Fraud Operations | 2026-12-15 |
| Add a staged rollout (canary on 5 percent of traffic) | Head of Payments Technology | 2026-12-15 |
| Add unit and range validation to the rule console | Head of Payments Technology | 2026-10-31 |
| Rewrite the notification wording with Client Care | Head of Fraud Operations | 2026-10-15 |
