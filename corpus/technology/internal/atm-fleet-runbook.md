---
title: "Shoreline ATM Operations Runbook"
id: "atm-fleet-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Infrastructure and Cloud"
version: "4.1"
effective: 2026-06-21
review: 2027-06-22
summary: "How to run Shoreline ATM: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["atm-fleet", "switchyard", "vaultline", "tidewater"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["atm-fleet-recovery-plan"]
related: ["atm-fleet-system-overview", "switchyard-system-overview", "vaultline-system-overview", "tidewater-system-overview", "incident-mgmt-standard"]
---

# Shoreline ATM Operations Runbook

## Purpose and scope

Shoreline ATM is the software and monitoring platform for the bank's 3,900 ATMs: terminal drivers, screens, configuration, software distribution and fault monitoring.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Shoreline ATM Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Shoreline ATM System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight software distribution completed and the fleet shows no terminal offline beyond the expected count.
2. Check fault alerts: cash-out, card reader, dispenser and communication errors.
3. Confirm the replenishment forecast was passed to Vaultline.
4. Review the previous day's fleet availability report.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Parameter and software distribution |
| 04:00 | Fleet availability report |
| 05:30 | Cash level extract to Vaultline |
| Continuous | Terminal heartbeat monitoring |
| Monthly | Software release and screen update |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Terminals offline | More than the normal number offline | Check the network region, then the host |
| Cash-out | Machine below cash threshold | Notify Vaultline replenishment |
| Authorization link down | Interface to Switchyard down | Page Switchyard on-call |

## Common incidents

### Region of ATMs offline

**Symptom:** Several ATMs lose communication

**Response:** Check the carrier circuit and the Tideline Network; open a linked incident.

### Dispenser fault

**Symptom:** A machine rejects dispensing

**Response:** Dispatch the field technician through the service provider.

### Screen update failure

**Symptom:** Machines show old screens

**Response:** Redistribute the package and confirm the terminal version.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Shoreline ATM on-call.
2. **Shoreline ATM application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday early morning, rolled out by region; no software releases in the week before holiday weekends. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Shoreline ATM System Overview* needs the owner of the connected system as an approver.
