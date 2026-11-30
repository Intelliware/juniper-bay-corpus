---
title: "Post-Incident Review: Quay Order Latency on Skyward (June 2026)"
id: "technology-incident-review-06"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-06-19
summary: "Review of an autoscaling policy that slowed order entry for self-directed investors during a market open."
systems: [quay, cloud-platform, market-data-hub]
related: [quay-runbook, cloud-standard, cloud-migration-wave-3-charter]
---

# Post-Incident Review: Quay Order Latency on Skyward (June 2026)

## Summary

On 8 June 2026 order entry on the Quay direct investing platform ran slowly for **66 minutes** after the market open. Orders were accepted but confirmations took more than three seconds, and some clients resubmitted orders. Severity 2.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 09:30 | Market open; order volumes ahead of forecast after a market news event |
| 09:38 | Latency alert on order confirmation |
| 09:52 | Platform engineers scale the order service manually; improvement is partial |
| 10:20 | Autoscaling policy identified as capped at a lower limit than the platform's tested peak |
| 10:38 | Cap lifted and latency returns to normal |

## Client impact

Several thousand self-directed investors experienced slow confirmations. Direct Investing operations cancelled a small number of duplicate orders at clients' request. No order was executed twice at the exchange.

## Root cause

An autoscaling ceiling set during the Wave 3 proof of concept stayed in place when the service was promoted to production. The ceiling was not part of the production readiness checklist.

## What went well

Duplicate order detection in Quay prevented duplicate execution. The Direct Investing team communicated through Signal Flag within thirty minutes.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add capacity limits to production readiness checklist | Head of Application Engineering | 2026-07-10 |
| Load test Quay at twice observed peak before Wave 3 cut-over | Head of Technology Resilience | 2026-09-30 |
| Review proof-of-concept settings carried into production for all Wave 3 workloads | Head of Infrastructure and Cloud | 2026-07-31 |
