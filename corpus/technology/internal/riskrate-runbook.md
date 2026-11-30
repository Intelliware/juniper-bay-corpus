---
title: "RiskRate Operations Runbook"
id: "riskrate-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "4.3"
effective: 2026-09-27
review: 2027-09-28
summary: "How to run RiskRate: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["riskrate", "fathom", "crestline", "meridian-risk"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["riskrate-recovery-plan"]
related: ["riskrate-system-overview", "fathom-system-overview", "crestline-system-overview", "meridian-risk-system-overview", "incident-mgmt-standard"]
---

# RiskRate Operations Runbook

## Purpose and scope

RiskRate calculates borrower and facility risk ratings for commercial and corporate exposures. It runs the approved rating models and stores the ratings, supporting capital and provisioning calculations.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *RiskRate Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *RiskRate System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the nightly ratings refresh completed.
2. Check the model versions in production match the Model Registry.
3. Review ratings with missing or stale inputs.
4. Confirm the feeds to Meridian, Crestline and Provision ran.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 20:00 | Financial statement and input load |
| 22:00 | Ratings refresh |
| 01:00 | Feed to Meridian and Crestline |
| 02:00 | Feed to Provision |
| Quarterly | Model release after validation |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Refresh failed | Ratings job ended in error | Rerun and notify Credit Risk Analytics |
| Version mismatch | Production model differs from the registry | Treat as a priority 2 incident |
| Service errors | Error rate above normal | Page Application Engineering on-call |

## Common incidents

### Ratings missing

**Symptom:** A borrower shows no rating after the refresh

**Response:** Check the inputs for that borrower and rerun the rating.

### Wrong model version in production

**Symptom:** Version differs from the approved one

**Response:** Roll back through change management and inform Model Risk Management.

### Downstream feed late

**Symptom:** Meridian or Provision waiting

**Response:** Rerun the feed and notify the downstream owners.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the RiskRate on-call.
2. **RiskRate application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Thursday evening and approved quarterly model release dates. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *RiskRate System Overview* needs the owner of the connected system as an approver.
