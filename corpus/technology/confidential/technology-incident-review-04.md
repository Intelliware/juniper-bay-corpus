---
title: "Post-Incident Review: Causeway Rate-Limit Misconfiguration (March 2026)"
id: "technology-incident-review-04"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-03-27
summary: "Review of an API gateway rate-limit change that caused client-facing API calls to fail during a morning peak."
systems: [api-gateway, gull, webbank, open-banking]
related: [technology-quarterly-review-fy2026-q2, cab-minutes-2026-05, change-mgmt-standard]
---

# Post-Incident Review: Causeway Rate-Limit Misconfiguration (March 2026)

## Summary

On 18 March 2026 a rate-limit configuration change on the Causeway API gateway, classed as a standard change, caused **17.6 percent of API calls** to be rejected for 52 minutes during the morning peak. Gull, Shorefront and open banking partners saw errors. Severity 1.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 08:02 | Configuration change applied after single-peer review |
| 08:11 | Error rates rise on balance and transfer calls |
| 08:19 | Alert fires on the gateway rejection rate |
| 08:24 | Severity 1 declared |
| 08:46 | Rollback considered; configuration found to have propagated unevenly |
| 08:54 | Corrected configuration applied |

## Client impact

Clients saw "something went wrong" messages and retries; open banking partners received error responses and some paused polling. No payments were lost, since payment-initiating calls used idempotency keys and retries were safe.

## Root cause

The change set a per-client limit as a per-second value where the intended unit was per-minute, and the staging environment had too little traffic to expose it. The change had been reviewed by one peer from the same team.

## What went well

Idempotency design prevented duplicate payments. The bridge reached the right engineers within five minutes of declaration.

## Actions

| Action | Owner | Due |
|---|---|---|
| Independent review rule for tier 1 configuration changes | Head of IT Service Management | 2026-06-30 |
| Synthetic checks for rate limits | Head of Application Engineering | 2026-05-15 |
| Add unit validation to gateway configuration schema | Head of Enterprise Architecture | 2026-05-29 |
