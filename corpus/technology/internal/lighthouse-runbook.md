---
title: "Lighthouse Operations Runbook"
id: "lighthouse-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "4.4"
effective: 2026-03-15
review: 2027-03-16
summary: "How to run Lighthouse: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["lighthouse", "tidewater", "bayline", "cardinal", "compass", "chorus", "wavelength"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["lighthouse-recovery-plan"]
related: ["lighthouse-system-overview", "tidewater-system-overview", "bayline-system-overview", "cardinal-system-overview", "incident-mgmt-standard"]
---

# Lighthouse Operations Runbook

## Purpose and scope

Lighthouse is the bank's customer relationship management platform and the 360-degree client view used by branch, contact-centre and advisor staff. It shows accounts, products, interactions, notes and next-best-action prompts.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Lighthouse Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Lighthouse System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the provider status page and the tenant health check show normal.
2. Check the nightly account summary sync from Tidewater and Cardinal completed.
3. Review failed single sign-on logins reported to Helm.
4. Confirm the Chorus screen-pop returns the client record in under normal time.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Account summary sync from Tidewater |
| 02:00 | Card summary sync from Cardinal |
| 03:00 | Bayline pipeline sync |
| 04:00 | Wavelength offers refresh |
| Weekly | Data quality and duplicate client report |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Integration failure | Any flow failing for more than 15 minutes | Check Slipway first, then the provider's API health |
| SSO failure rate | Above normal for 10 minutes | Engage Helm support |
| Provider incident notice | Any priority 1 or 2 notice | Open a linked incident in Deckhand |

## Common incidents

### Client view shows stale balances

**Symptom:** Agents report outdated balances

**Response:** Check the last successful sync; rerun the sync and tell agents to use the Tidewater inquiry screen.

### Screen-pop not working

**Symptom:** Chorus agents don't see the client

**Response:** Check Chorus integration credentials and the provider API.

### Duplicate client records

**Symptom:** Two profiles for one client

**Response:** Route to the Client Data team; do not merge in production without the documented approval.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Lighthouse on-call.
2. **Lighthouse application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The provider's support desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Provider releases are on its calendar with advance notice; Juniper Bay configuration changes follow the Wednesday window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Lighthouse System Overview* needs the owner of the connected system as an approver.
