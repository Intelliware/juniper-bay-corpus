---
title: "Payments Incident Review: Real-Time Rail Connectivity Loss After Network Change"
id: payments-incident-review-03
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-06-24
summary: "Post-incident review of the June 2026 Severity 1 loss of Real-Time Rail connectivity after a planned network change."
systems: [rtr-gateway, current, beacon, portside, gull]
related: [payments-risk-committee-minutes-2026-09, real-time-rail-launch-status-report, rtr-payments-operating-guide, payments-quarterly-review-fy2026-q3]
---

# Payments Incident Review: Real-Time Rail Connectivity Loss After Network Change

## Summary

On 9 June 2026 the RTR Gateway lost connectivity to the Real-Time Rail exchange for 53 minutes after a planned network change on a firewall in the private cloud environment. During the loss, 21,400 outgoing payments were declined with a retry message and incoming payments were rejected back to senders. The incident was Severity 1.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 22:00 | Approved network change begins |
| 22:18 | Change completed; automatic checks report success |
| 22:34 | Heartbeat to the Real-Time Rail exchange fails |
| 22:39 | Alert reaches Payments Operations on-call |
| 22:44 | Severity 1 declared; Real-Time Payments unit informs clients using alternative channels |
| 23:09 | Rule diagnosed as blocking a keep-alive port |
| 23:27 | Rule corrected; heartbeat restored |
| 23:32 | Test payments succeed and service resumes |

## Client impact

21,400 outgoing payments declined, mostly payroll and bill-related. Clients received a clear error and were told to retry or to use wires. Incoming payments rejected to senders numbered 3,900. No funds were lost. Eleven clients with time-sensitive payroll switched to wires and paid the standard wire fee under a goodwill waiver.

## Root cause

The firewall rule for a keep-alive port was changed in a bundle with unrelated updates. The change record described the rule as "tidy-up" and the Real-Time Rail dependency was not listed. The post-change test checked outbound traffic but not the exchange heartbeat. Real-Time Rail traffic is lowest after 22:00, so the change calendar treated it as low risk, but a 24/7 service has no safe window.

## What went well

- Alerts reached Payments Operations within five minutes.
- Staff followed the runbook: payments were declined with a safe error and not queued.
- Wire services remained available as a fallback.

## What did not go well

- The change record did not list the dependency.
- The first 15 minutes were spent suspecting the Real-Time Rail exchange instead of local changes.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add the RTR Gateway to the dependency map used by change approval | Head of Real-Time Payments | 2026-09-30 |
| Add heartbeat verification to post-change checks for network changes | Head of Payments Technology | 2026-09-30 |
| Require a recent-changes check at the start of every Severity 1 bridge | Head of Payments Operations | 2026-08-31 |
| Reimburse waived wire fees through goodwill budget | Head of Real-time Products, Payments | 2026-07-15 |
