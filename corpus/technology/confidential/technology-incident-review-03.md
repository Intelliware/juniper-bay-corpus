---
title: "Post-Incident Review: Shoreline ATM Cash Dispenser Fault After Software Release (January 2026)"
id: "technology-incident-review-03"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-02-06
summary: "Review of an ATM software release that caused cash dispenser errors on part of the Shoreline ATM fleet."
systems: [atm-fleet, vaultline, network]
related: [atm-fleet-runbook, atm-fleet-system-overview, cab-minutes-2026-01]
---

# Post-Incident Review: Shoreline ATM Cash Dispenser Fault After Software Release (January 2026)

## Summary

On 24 January 2026 a Shoreline ATM software release deployed overnight to the fleet caused cash dispensing errors on **1,274 ATMs** of a particular hardware model. Clients could check balances but cash withdrawals failed or were reversed. Severity 1 for the fleet, restored over the morning.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 02:00 | Phased release begins; first wave covers 300 ATMs |
| 06:30 | Fleet monitoring shows rising dispenser faults; release continues on schedule |
| 07:45 | Contact centre reports client complaints |
| 08:05 | Severity 1 declared; release halted |
| 09:20 | Rollback package approved by the Change Advisory Board delegate |
| 12:10 | Affected ATMs restored |

## Client impact

Withdrawals failed or were reversed on affected ATMs during the morning. Cash orders were not affected. Branch staff were told to direct clients to branch cash service; Vaultline reported higher branch cash demand.

## Root cause

A driver update in the release did not handle a firmware variant found only on one hardware model. The pilot ring contained ATMs of other models only. The release halting rule keyed on error rate across the fleet, so a model-specific fault did not trip it.

## What went well

Rollback packages had been staged, and Operations Centres had a tested manual fallback for withdrawal counts.

## Actions

| Action | Owner | Due |
|---|---|---|
| Include every hardware model in the pilot ring | Head of Infrastructure and Cloud | 2026-03-13 |
| Halt rule by model as well as fleet | Head of Operations Centres | 2026-03-13 |
| Monitoring alert on dispenser faults within 15 minutes | Head of Infrastructure and Cloud | 2026-02-27 |
