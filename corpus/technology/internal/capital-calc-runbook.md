---
title: "Plimsoll Operations Runbook"
id: capital-calc-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Data and Analytics (including AI)"
version: "1.3"
effective: 2026-06-22
review: 2027-06-22
summary: "How to run Plimsoll: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [capital-calc, riskrate, meridian-risk, ledgerline, tributary]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [capital-calc-recovery-plan]
related: [capital-calc-system-overview, riskrate-runbook, meridian-risk-runbook, keystone-alm-runbook, incident-mgmt-standard]
---

# Plimsoll Operations Runbook

## Purpose and scope

This runbook is for the Capital Management technology on-call, the service desk and the Data and Analytics support team. It describes the routine, alerts and common fixes for Plimsoll. Recovery objectives and test results are in the confidential *Plimsoll Disaster Recovery and Resilience Plan*. System context is in the *Plimsoll System Overview*.

## Daily checks

Log in Deckhand before 08:00 Eastern.

1. Confirm the daily exposure load from Tributary completed and its control totals agree with Ledgerline.
2. Check the credit parameter file from RiskRate is the expected version.
3. Confirm the market risk and CVA inputs from Meridian arrived.
4. Review the previous run for failed exposure classes and the unmapped exposure count.
5. During reporting weeks, check the sign-off status of the run.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| 04:00 | Exposure and parameter load |
| 05:30 | Daily RWA estimate run |
| 07:00 | Run summary published to Capital Management |
| Sixth working day | Month-end official capital run |
| Tenth working day | Regulatory return extract to Ledgerline |
| Quarterly | Full run with sign-off for the Disclosure Committee |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Input control total variance | Load does not agree with the source | Hold the run; contact the source owner |
| Unmapped exposures | Count above tolerance | Capital Management maps the products; rerun |
| Parameter version mismatch | Wrong RiskRate or rules version | Stop; confirm with Capital Management |
| Run duration | Run exceeds its window | Scale compute; notify Capital Management |
| Lineage write failure | Results saved without lineage | Do not publish; page Application Engineering |

## Common incidents

### RWA jumps between days

**Symptom:** The daily estimate moves far more than expected.

**Response:** Compare exposure classes. A moved total is more often a duplicate or missing load than a business change. Capital Management decides whether to rerun.

### Run fails for an exposure class

**Symptom:** One class errors.

**Response:** Check the parameter file for that class; rerun the class alone once fixed. The failed run is retained for audit.

### Result will not reconcile to Ledgerline

**Symptom:** Exposure totals differ.

**Response:** Check the as-of dates and the treatment of off-balance-sheet items; Finance and Capital Management agree the correction.

## Escalation

1. **Service desk** logs the incident and pages the Plimsoll on-call.
2. **Application support** works this runbook.
3. **Incident manager** for priority 1 and 2; any incident that threatens a regulatory submission deadline is priority 2 at minimum, and the Head of Regulatory Reporting is informed.

## Change windows

Sunday windows, never in the five working days before a regulatory submission. Parameter and rules changes need Capital Management approval and, where a model is involved, Model Risk Management.
