---
title: "Mooring Operations Runbook"
id: mooring-idp-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Cyber Security"
version: "4.2"
effective: 2026-08-03
review: 2027-08-03
summary: "How to run Mooring: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [mooring-idp, gull, webbank, portside, chorus, open-banking]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [mooring-idp-recovery-plan]
related: [mooring-idp-system-overview, mooring-idp-recovery-plan, gull-system-overview, webbank-system-overview, portside-system-overview]
---

# Mooring Operations Runbook

## Purpose and scope

Mooring authenticates clients across digital and contact-centre channels. This runbook covers the authentication and session tiers, passcode and push delivery, rate limiting and certificate renewal.

This runbook is for the service desk, the operations on-call and the Cyber Security support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Mooring Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Mooring System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm login success rate, passcode delivery rate and token issuance latency are inside normal range.
2. Check that both cluster sites show healthy and balanced load.
3. Review the overnight credential-stuffing and lockout report with Cyber Security.
4. Verify the certificate and signing key expiry dashboard has nothing inside 30 days.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Authentication and session processing |
| 02:00 | Directory synchronization and enrolment cleanup |
| 03:00 | Session store compaction |
| 04:30 | Key and certificate rotation window (when due) |
| Weekly | Authentication policy review with Cyber Security |
| Monthly | Failover test of one cluster node during low traffic |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Login success drop | Success rate drops more than 8 points for 5 minutes | Check recent releases, the passcode provider and the directory tier |
| Passcode delivery failure | Delivery failure above 5 percent | Fail over to the alternate delivery route and engage the provider |
| Token latency | Token issuance above 800 milliseconds for 5 minutes | Scale the session tier; check the session store |
| Attack signature | Login attempt rate beyond rate-limit baseline | Cyber Security tightens rate limits and notifies the Security Operations Centre |

## Common incidents

### Clients can't log in

**Symptom:** Login failure widespread across channels

**Response:** Check the directory and the session tier. If the cause is a release, roll back using the emergency path. Tell Chorus to authenticate callers by the approved fallback.

### Passcodes not delivered

**Symptom:** Clients report missing codes

**Response:** Switch to the alternate delivery route and prompt for push approval if enrolled.

### Credential attack

**Symptom:** Spike in failed logins from a small set of sources

**Response:** Block through the edge defences with Cyber Security, notify Fraud Operations and watch for successful logins from the same sources.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Mooring on-call.
2. **Mooring application support.** First technical response, on call around the clock. Works the runbook steps and engages the Security Operations Centre for attack indicators.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Cyber Security as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Tuesday or Wednesday between 02:00 and 04:00 Eastern, one site at a time, because logins never stop. Changes that alter authentication policy also need the Chief Information Security Officer's delegate. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Mooring System Overview* needs the owner of the connected system as an approver.
