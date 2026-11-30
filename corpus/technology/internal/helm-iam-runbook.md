---
title: "Helm Operations Runbook"
id: helm-iam-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Cyber Security"
version: "1.1"
effective: 2026-04-04
review: 2027-04-04
summary: "How to run Helm: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [helm-iam, crewlist, service-desk]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [helm-iam-recovery-plan]
related: [helm-iam-system-overview, helm-iam-recovery-plan, crewlist-system-overview, service-desk-system-overview]
---

# Helm Operations Runbook

## Purpose and scope

Helm provides workforce single sign-on, access governance and privileged access. This runbook covers the sign-on tier, the leaver feed, certification campaigns and the privileged credential vault.

This runbook is for the service desk, the operations on-call and the Cyber Security support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Helm Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Helm System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm sign-on success rate and latency are normal across the main application groups.
2. Check the Crewlist leaver feed arrived and that accounts for leavers were disabled within the target.
3. Review failed provisioning tickets in Deckhand.
4. Confirm the privileged vault rotation job completed and no check-out is open beyond its time limit.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Single sign-on and session processing |
| 01:00 | Crewlist joiner, mover and leaver feed |
| 02:00 | Role and entitlement reconciliation against target systems |
| 03:00 | Privileged credential rotation |
| Quarterly | Access certification campaigns |
| Monthly | Break-glass account test |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Sign-on failure rate | Failure rate above 3 percent for 5 minutes | Check the identity store and the federation tier |
| Leaver feed missing | Feed not received by 03:00 | Contact Crewlist support; Cyber Security disables urgent leavers manually from the HR list |
| Vault unavailable | Privileged vault not responding | Invoke the break-glass procedure for urgent access; page Cyber Security on-call |
| Orphan accounts | Accounts with no active owner above the threshold | Open a clean-up task for the application owners |

## Common incidents

### Single sign-on outage

**Symptom:** Employees can't reach applications

**Response:** Check the sign-on tier and identity store; if the outage will exceed 15 minutes, inform the Technology and Cyber Risk Committee chair and the service desk to use the approved communication.

### Leaver not disabled

**Symptom:** A leaver account remains active

**Response:** Disable the account immediately and review activity in Lookout; record the failure in Deckhand.

### Vault check-out fails during an incident

**Symptom:** An engineer can't check out a privileged account

**Response:** Use the break-glass route with dual approval from the incident manager and the Cyber Security on-call; every use is reviewed the next day.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Helm on-call.
2. **Helm application support.** First technical response. Works the runbook steps and engages Cyber Security leadership for any privileged access issue.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Cyber Security as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 04:00 Eastern. Changes to the privileged vault need the Head of Cyber Security as approver. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Helm System Overview* needs the owner of the connected system as an approver.
