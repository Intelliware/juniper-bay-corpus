---
title: "Tributary Operations Runbook"
id: tributary-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Data and Analytics (including AI)"
version: "4.2"
effective: 2026-09-02
review: 2027-09-02
summary: "How to run Tributary: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [tributary, esb, ledgerline, meridian-risk, wavelength, estuary]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [tributary-recovery-plan]
related: [tributary-system-overview, tributary-recovery-plan, esb-system-overview, ledgerline-system-overview, meridian-risk-system-overview]
---

# Tributary Operations Runbook

## Purpose and scope

Tributary is the enterprise lakehouse and data catalogue. This runbook covers the nightly pipelines, quality checks, the catalogue and lineage service and the serving layer.

This runbook is for the service desk, the operations on-call and the Data and Analytics (including AI) support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Tributary Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Tributary System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight pipelines completed and that certified datasets were published before 06:00.
2. Review the data quality dashboard for failed checks on critical datasets.
3. Check storage cost and capacity alerts against the cloud budget.
4. Confirm that catalogue and lineage updates ran.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 22:00 | Core extracts land from Tidewater, Keelson, Cardinal and Anchor |
| 23:30 | Raw to curated transformation |
| 01:30 | Certified dataset build and quality checks |
| 03:00 | Finance and risk dataset publish to Ledgerline and Meridian Risk |
| 05:00 | Catalogue and lineage refresh |
| 06:00 | Serving layer cache warm-up |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Pipeline failure | A critical pipeline fails or is late by 30 minutes | Page Data Engineering on-call; check upstream extract timestamps |
| Quality check failure | A critical dataset fails certification | Hold publication, notify the data steward and the dataset's consumers |
| Cost anomaly | Daily spend above 130 percent of forecast | Check for runaway queries; cloud platform team applies guardrails |
| Access anomaly | Unusual bulk query by one user | Notify Cyber Security and the data steward |

## Common incidents

### Source extract arrives late

**Symptom:** Downstream certified datasets missed 06:00

**Response:** Run the pipeline when the extract lands, tell Finance and Risk reporting of the delay and record the impact in Deckhand.

### Quality failure on a regulatory dataset

**Symptom:** Certification blocked on completeness

**Response:** Do not override the check. The data steward decides, and Ledgerline's owner is told before the data is used.

### Runaway analytic query

**Symptom:** Serving layer slow for all users

**Response:** Terminate the query under the platform's query governance, and contact the owner.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Tributary on-call.
2. **Tributary application support.** First technical response. Works the runbook steps and engages the source system team where an extract is late.
3. **Third line.** The in-house development team with the Head of Data and Analytics (including AI) as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Cloud releases are rolled out through Shipwright pipelines in the Tuesday and Wednesday window between 22:00 and 02:00 Eastern; schema changes to certified datasets need the dataset owner's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Tributary System Overview* needs the owner of the connected system as an approver.
