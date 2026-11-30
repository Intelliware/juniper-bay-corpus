---
title: "Signal Flag Fraud Alert Delays: Post-Incident Review"
id: digital-incident-review-02
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-03-13
summary: "Post-incident review of the 27 February 2026 delay in fraud alert delivery from Signal Flag after a consumer deployment left a message queue unattended."
systems: [notify, beacon, gull]
policies: [incident-mgmt-standard, fraud-mgmt-policy]
related: [notify-runbook, notify-recovery-plan, digital-quarterly-review-fy2026-q2, digital-council-minutes-2026-05, fraud-mgmt-policy]
---

# Signal Flag Fraud Alert Delays: Post-Incident Review

## Summary

On Friday 27 February 2026 a deployment to Signal Flag left one of its priority queues without a running consumer. Fraud alerts raised by Beacon sat in the queue and were delivered late, by up to 61 minutes. In all, 38,400 fraud alerts were delayed. No alert was lost. The incident was classified Severity 2, and the Fraud Operations team was informed because alert timeliness is a control in the fraud framework.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 13:02 | Signal Flag release deployed with new queue naming |
| 13:05 | Consumer for the fraud alert queue fails to bind to the renamed queue |
| 13:36 | A Fraud Operations analyst reports that a client received an alert long after a declined transaction |
| 13:48 | Signal Flag on-call confirms queue depth is growing with no consumer |
| 13:58 | Release rolled back |
| 14:06 | Consumer binds; backlog drains; the oldest alert had waited 61 minutes |
| 14:40 | Backlog cleared; incident closed after verification |

## Client impact

38,400 fraud alerts were delayed by between 2 and 61 minutes. Alerts are used by clients to confirm or dispute a card transaction. Beacon's controls on the card were unaffected, but clients who would have confirmed a legitimate transaction were left with the card declined for longer, and a small number of clients who would have disputed a fraudulent transaction were notified late. The Fraud Operations team contacted 410 clients proactively.

## Root cause

A queue naming convention change was made in the release. The consumer configuration was not updated and the deployment pipeline's smoke test checked that the service was healthy but not that each queue had a consumer. There was no alarm on backlog age; the only alarm was on total queue depth with a threshold far above the volume of fraud alerts.

## What went well

- A Fraud Operations analyst noticed the delay quickly and escalated through the right channel.
- Rollback was clean and no alert was lost.
- Idempotency keys prevented duplicate alerts when the backlog drained.

## What did not go well

- Detection came from the business, not from monitoring.
- The release was done on a Friday afternoon, outside the preferred window.

## Actions

| Action | Owner | Due |
|---|---|---|
| Alarm on oldest message age for every queue, with a tight threshold for fraud alerts | Head of Mobile Banking | 2026-05-29 |
| Pipeline smoke test to assert every queue has a consumer | Head of Mobile Banking | 2026-04-17 |
| Restrict priority queue changes to the standing change window | Head of IT Service Management | 2026-04-30 |
| Review alert timeliness as a control with Fraud Operations | Head of Fraud Operations | 2026-05-15 |
