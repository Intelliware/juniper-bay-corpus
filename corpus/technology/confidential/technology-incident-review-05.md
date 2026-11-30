---
title: "Post-Incident Review: Slipway Queue Backlog Delays Notifications (April 2026)"
id: "technology-incident-review-05"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-05-08
summary: "Review of a Slipway queue configuration change that delayed balance-change events and client notifications."
systems: [esb, notify, tidewater, gull]
related: [technology-quarterly-review-fy2026-q2, cab-minutes-2026-05, arb-minutes-2026-01]
---

# Post-Incident Review: Slipway Queue Backlog Delays Notifications (April 2026)

## Summary

On 22 April 2026 a queue configuration change on Slipway caused a backlog of balance-change events. About **1.9 million notifications** from Signal Flag were delayed by up to three hours, including low-balance alerts and card transaction alerts. Severity 1 for the integration platform.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 10:15 | Configuration change reduces consumer concurrency on the events queue |
| 11:40 | Queue depth alert raised, categorised as informational |
| 12:50 | Contact centre sees clients reporting missing alerts |
| 13:20 | Severity 1 declared |
| 14:05 | Concurrency restored; backlog begins to drain |
| 16:40 | Backlog cleared |

## Client impact

Clients received delayed alerts, some after they had already acted on balances. Transactions themselves were unaffected. A subset of fraud alerts to clients was also late, and Fraud Operations contacted clients where a decision was time-sensitive.

## Root cause

The concurrency parameter was set by a template copied from a lower-volume queue. The queue depth alert was set at a threshold sized for that lower-volume queue, so it classified a serious backlog as informational.

## What went well

Fraud Operations recognised the effect on fraud alerts and contacted clients manually. The drain strategy avoided duplicate notification storms.

## Actions

| Action | Owner | Due |
|---|---|---|
| Review queue depth thresholds for all tier 1 queues | Head of Application Engineering | 2026-06-30 |
| Remove copy-forward of configuration templates across queues | Head of Enterprise Architecture | 2026-07-15 |
| Adopt event streaming reference pattern for alerts | Head of Application Engineering | 2026-12-15 |
