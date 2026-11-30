---
title: "Estuary Operations Runbook"
id: estuary-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Data and Analytics (including AI)"
version: "2.1"
effective: 2026-03-14
review: 2027-03-14
summary: "How to run Estuary: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [estuary, tributary, beacon, pilot, wavelength]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [estuary-recovery-plan]
related: [estuary-system-overview, estuary-recovery-plan, tributary-system-overview, beacon-system-overview, pilot-system-overview]
---

# Estuary Operations Runbook

## Purpose and scope

Estuary is the machine-learning and generative AI platform. This runbook covers the feature store, model serving, the registry and the LLM gateway.

This runbook is for the service desk, the operations on-call and the Data and Analytics (including AI) support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Estuary Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Estuary System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm that model serving endpoints are healthy and latency is within their service levels.
2. Check feature store freshness for the real-time features used by Beacon and Pilot.
3. Review the LLM gateway for blocked requests or content filter failures.
4. Check the overnight training jobs and the cost report.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Online feature serving and model endpoints |
| 02:00 | Offline feature materialization from Tributary |
| 03:30 | Scheduled model retraining jobs |
| 05:00 | Drift and performance monitoring run |
| Weekly | Model registry promotion window for approved models |
| Monthly | LLM gateway usage report to the Data and AI Governance Council |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Endpoint latency | A critical endpoint above its latency target for 3 minutes | Scale out the serving tier; if not recovered, consuming systems use the cached model |
| Feature staleness | Online feature older than its freshness limit | Check the materialization job and the upstream feed |
| Model drift | Drift beyond tolerance for a production model | Notify Model Risk Management and the model owner; do not retrain without approval |
| LLM gateway error rate | Error rate above 5 percent | Check the provider connection and fail over to the secondary model route |

## Common incidents

### Model endpoint slow at peak

**Symptom:** Beacon scoring latency rises

**Response:** Scale the serving tier and, if needed, move Beacon to its cached model while a fix is applied.

### Feature store stale

**Symptom:** Fraud features not updated since the overnight run

**Response:** Re-run materialization; flag affected decisions to Fraud Operations.

### LLM gateway rejects legitimate requests

**Symptom:** A use case is blocked by a content filter

**Response:** Do not disable filters. Review the filter log with the use case owner and the Responsible AI lead and log the exception request.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Estuary on-call.
2. **Estuary application support.** First technical response. Works the runbook steps and brings in the model owner for model-specific problems.
3. **Third line.** The in-house development team with the Head of Data and Analytics (including AI) as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Platform releases on Tuesday or Wednesday between 22:00 and 02:00 Eastern through Shipwright. A model release needs the model owner and Model Risk Management sign-off and follows the model change procedure, not the platform window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Estuary System Overview* needs the owner of the connected system as an approver.
