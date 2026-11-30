---
title: "ClaimsDesk Operations Runbook"
id: "claimsdesk-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.3"
effective: 2026-04-13
review: 2027-04-14
summary: "How to run ClaimsDesk: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["claimsdesk", "lifeline", "creditor-link", "current", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["claimsdesk-recovery-plan"]
related: ["claimsdesk-system-overview", "lifeline-system-overview", "creditor-link-system-overview", "current-system-overview", "incident-mgmt-standard"]
---

# ClaimsDesk Operations Runbook

## Purpose and scope

ClaimsDesk handles claims intake, adjudication and payment for creditor, life, health and travel insurance.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *ClaimsDesk Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *ClaimsDesk System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the provider status and sign-on health.
2. Check that claim intake from digital and call-centre channels has reached the queue.
3. Review the payment file to Current for the previous day.
4. Confirm the Lifeline and Creditor Link synchronizations completed.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 02:00 | Lifeline coverage synchronization |
| 03:00 | Creditor Link enrolment synchronization |
| 05:00 | Claim queue extract for the continuity share |
| 10:00 | Claim payment file to Current |
| 16:00 | Payment release cut-off |
| 22:00 | Accounting file to Anchor |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Payment file failure | File not accepted by Current | Resend after validation and notify Insurance Claims |
| Synchronization failure | Any coverage sync failing | Rerun and confirm row counts with Lifeline |
| Provider incident notice | Any priority 1 or 2 notice | Open a linked incident in Deckhand |

## Common incidents

### Claim not received in the queue

**Symptom:** A client reports a submitted claim not visible

**Response:** Check the intake channel logs, resubmit the claim record and confirm the claimant by phone.

### Payment rejected by Current

**Symptom:** A claim payment is returned

**Response:** Correct the payee account details under dual control and resubmit; review for fraud indicators first.

### Coverage mismatch

**Symptom:** Adjuster sees no coverage for an enrolled client

**Response:** Run the Lifeline or Creditor Link synchronization for that policy and check the enrolment date.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the ClaimsDesk on-call.
2. **ClaimsDesk application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The provider's support desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Provider calendar. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *ClaimsDesk System Overview* needs the owner of the connected system as an approver.
