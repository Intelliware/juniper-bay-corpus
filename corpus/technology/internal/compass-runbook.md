---
title: "Compass Operations Runbook"
id: "compass-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-06-23
review: 2027-06-24
summary: "How to run Compass: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["compass", "lighthouse", "ballast", "tiller", "verity"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["compass-recovery-plan"]
related: ["compass-system-overview", "lighthouse-system-overview", "ballast-system-overview", "tiller-system-overview", "incident-mgmt-standard"]
---

# Compass Operations Runbook

## Purpose and scope

Compass is the advisor desktop for wealth: client households, financial plans, suitability and KYC records and portfolio proposals.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Compass Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Compass System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the provider status and sign-on health.
2. Check the overnight position and valuation load from Ballast.
3. Review failed suitability and KYC record synchronizations.
4. Confirm the Lighthouse household synchronization completed.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 02:00 | Position and valuation load from Ballast |
| 03:00 | Household synchronization with Lighthouse |
| 04:00 | KYC refresh from Mariner KYC |
| 05:00 | Offline household report extract |
| Monthly | Provider release review |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Load failure | Position load missing by 05:00 | Rerun and inform Advisor Support |
| Sign-on failures | Failure rate above normal for 10 minutes | Engage Helm operations |
| Provider incident notice | Any priority 1 or 2 notice | Open a linked incident in Deckhand |

## Common incidents

### Positions out of date

**Symptom:** Advisors see yesterday's balances

**Response:** Check the Ballast load, rerun it and tell advisors to confirm with the operations desk before trading.

### KYC record missing

**Symptom:** Suitability cannot be completed

**Response:** Synchronize from Mariner KYC and tell the advisor's compliance partner.

### Proposal will not generate

**Symptom:** The proposal tool returns an error

**Response:** Check the Tiller model service and the provider status, then retry.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Compass on-call.
2. **Compass application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The provider's support desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Provider releases per its calendar; configuration changes on Wednesday. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Compass System Overview* needs the owner of the connected system as an approver.
