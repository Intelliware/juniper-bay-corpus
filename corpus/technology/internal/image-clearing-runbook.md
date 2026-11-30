---
title: "Cheque Image Exchange Operations Runbook"
id: image-clearing-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Operations Centres"
version: "3.0"
effective: 2026-05-30
review: 2027-05-30
summary: "How to run Cheque Image Exchange: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [image-clearing, acss-gateway, teller-one, gull]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [image-clearing-recovery-plan]
related: [image-clearing-system-overview, image-clearing-recovery-plan, acss-gateway-system-overview, teller-one-system-overview, gull-system-overview]
---

# Cheque Image Exchange Operations Runbook

## Purpose and scope

Cheque Image Exchange captures, reads and exchanges cheque images. This runbook covers the intake tier, exception queues, the clearing cut-off and image archive.

This runbook is for the service desk, the operations on-call and the Operations Centres support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Cheque Image Exchange Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Cheque Image Exchange System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous day's exchange with the ACSS Gateway completed and the deposit batches balanced.
2. Check the exception queue size and age; items older than one business day are escalated.
3. Review the recognition confidence report for a drop in auto-read rate.
4. Confirm the scanner firmware status report and image archive capacity.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 19:00 | Branch capture cut-off; batches closed |
| 20:30 | Mobile deposit cut-off and quality sweep |
| 22:00 | Clearing package built and handed to ACSS Gateway |
| 05:30 | Incoming exchange items loaded |
| 06:30 | Returns and rejects applied to client accounts |
| 02:00 | Image archive and retention sweep |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Auto-read rate drop | Amount read rate falls more than 10 points below its baseline | Check the latest vendor model update and the scanner profile; page Application Engineering |
| Batch out of balance | Deposit total differs from item total | Hold the batch, send to Operations Centres for balancing |
| Archive nearing capacity | Archive above its warning level | Raise a capacity request with Infrastructure and Cloud |
| Exchange not acknowledged | Package not acknowledged by the clearing system | Check the ACSS Gateway queue and resend before cut-off |

## Common incidents

### Mobile deposits rejected for quality

**Symptom:** Many Gull deposits fail the quality check

**Response:** Check the recent app release and image quality thresholds; if a change caused the spike, tell the Digital Banking on-call.

### Scanner batch not transmitted

**Symptom:** A branch batch is open at close

**Response:** Contact the branch, close and transmit the batch remotely and keep the paper items for manual handling.

### Duplicate presentment

**Symptom:** The same cheque appears in two batches

**Response:** Place the item on hold, preserve both images and notify Fraud Operations.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Cheque Image Exchange on-call.
2. **Cheque Image Exchange application support.** First technical response. Works the runbook steps and brings in the vendor for recognition and scanner problems.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Operations Centres as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Saturday between 22:00 and Sunday 03:00 Eastern, when capture volumes are lowest. Recognition model updates are tested with a sample of live images first. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Cheque Image Exchange System Overview* needs the owner of the connected system as an approver.
