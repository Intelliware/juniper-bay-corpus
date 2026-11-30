---
title: "Teller One Operations Runbook"
id: "teller-one-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2025-11-18
review: 2026-11-19
summary: "How to run Teller One: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["teller-one", "tidewater", "lighthouse", "vaultline", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["teller-one-recovery-plan"]
related: ["teller-one-system-overview", "tidewater-system-overview", "lighthouse-system-overview", "vaultline-system-overview", "incident-mgmt-standard"]
---

# Teller One Operations Runbook

## Purpose and scope

Teller One is the branch platform for cash transactions, account opening and service requests. It is the screen tellers and platform representatives use for most daily branch work.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Teller One Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Teller One System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm branch start-of-day sign-on succeeded for all branches by 08:30.
2. Check the posting queue to Tidewater has no backlog.
3. Review the cash-drawer balancing exceptions report from the previous day.
4. Confirm the Vaultline cash-position feed updated.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 05:00 | Start-of-day reference data load |
| 07:30 | Branch opening checks |
| 18:30 | End-of-day branch close |
| 19:30 | Day-end export to Vaultline and Anchor |
| 23:00 | Journal archive |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Branch offline | Any branch with no heartbeat for 10 minutes | Check the network circuit, then the branch workstation |
| Posting backlog | Queue to Tidewater above normal | Check Slipway and Tidewater |
| Application errors | Error rate above normal | Page Branch Platforms on-call |

## Common incidents

### Branch cannot sign on

**Symptom:** Tellers cannot start the day

**Response:** Check Helm single sign-on and branch connectivity; if unresolved switch to the stand-in procedure.

### Cash drawer will not balance

**Symptom:** Differences at close

**Response:** Review the transaction journal for the drawer; escalate to Branch Operations if the difference is unresolved.

### Account opening fails

**Symptom:** Accounts not created

**Response:** Check Tidewater availability and Verity identity verification.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Teller One on-call.
2. **Teller One application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday evening and the Sunday window; branch-impacting changes avoid month-end and the first three business days of a month. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Teller One System Overview* needs the owner of the connected system as an approver.
