---
title: "Lifeline Operations Runbook"
id: "lifeline-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-06-25
review: 2027-06-26
summary: "How to run Lifeline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["lifeline", "claimsdesk", "anchor", "lighthouse"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["lifeline-recovery-plan"]
related: ["lifeline-system-overview", "claimsdesk-system-overview", "anchor-system-overview", "lighthouse-system-overview", "incident-mgmt-standard"]
---

# Lifeline Operations Runbook

## Purpose and scope

Lifeline is the policy administration platform for life, health and travel insurance products.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Lifeline Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Lifeline System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the provider status page and tenant health check are green.
2. Check the overnight premium billing and commission files completed.
3. Review the policy issuance queue for items older than one business day.
4. Confirm the ClaimsDesk and Lighthouse synchronizations ran.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Premium billing and collection files |
| 02:00 | Policy issuance and endorsement batch |
| 03:00 | ClaimsDesk coverage synchronization |
| 04:00 | Accounting and commission file to Anchor |
| 05:00 | Servicing extract for the continuity share |
| Monthly | Statutory and regulatory report generation |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Integration failure | Any flow failing for more than 15 minutes | Check Slipway first, then the provider's API status |
| Issuance backlog | Items waiting more than a business day | Insurance Operations reviews and re-queues stuck items |
| Provider incident notice | Any priority 1 or 2 notice from the provider | Open a linked incident in Deckhand and notify the Insurance duty manager |

## Common incidents

### Policy not issued after sale

**Symptom:** The advisor sees the sale but no policy number

**Response:** Check the issuance queue and the underwriting decision, then reissue the request through the provider's administration screen.

### Premium reconciliation break

**Symptom:** Collected premium differs from billed premium

**Response:** Compare the Creditor Link and bank feeds, identify missing items and post adjustments under Finance approval.

### Coverage not visible in ClaimsDesk

**Symptom:** A claim cannot find the policy

**Response:** Rerun the coverage synchronization for the policy and confirm in both systems.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Lifeline on-call.
2. **Lifeline application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The provider's support desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Provider calendar. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Lifeline System Overview* needs the owner of the connected system as an approver.
