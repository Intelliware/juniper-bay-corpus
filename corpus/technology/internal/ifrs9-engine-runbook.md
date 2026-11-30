---
title: "Provision Operations Runbook"
id: ifrs9-engine-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Data and Analytics (including AI)"
version: "3.1"
effective: 2026-02-27
review: 2027-02-27
summary: "How to run Provision: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [ifrs9-engine, tributary, ledgerline, riskrate]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [ifrs9-engine-recovery-plan]
related: [ifrs9-engine-system-overview, ifrs9-engine-recovery-plan, tributary-system-overview, ledgerline-system-overview, riskrate-system-overview]
---

# Provision Operations Runbook

## Purpose and scope

Provision calculates IFRS 9 expected credit loss. This runbook covers the monthly run, data preparation, staging, scenario processing, result review and the hand-off to Ledgerline.

This runbook is for the service desk, the operations on-call and the Data and Analytics (including AI) support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Provision Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Provision System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm that the data feeds from Tributary and RiskRate arrived and passed completeness checks.
2. On run days, check each stage of the run against the calendar.
3. Review the data quality exceptions list with the Credit Risk data steward.
4. Confirm that the model repository version matches the approved production versions.

## Schedule

The run is monthly; business days are counted from the start of the month. Times are Eastern.

| Time | Job or event |
|---|---|
| Business day 2 | Data preparation from Tributary and RiskRate |
| Business day 3 | Staging engine run |
| Business day 4 | Scenario calculation across the base, upside and downside scenarios |
| Business day 5 | Aggregation and review by Finance and Credit Risk |
| Business day 6 | Results to Ledgerline |
| Quarterly | Model backtesting and the Disclosure Committee allowance pack |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Data completeness | Feed record count below control total | Hold the run and request a resend from the source owner |
| Run stage overrun | A stage exceeds 150 percent of its normal duration | Check cluster capacity and long-running scenario jobs |
| Stage migration anomaly | Stage 2 share changes more than the approved tolerance | Hold the results for review by Credit Risk |
| Model version mismatch | Production model differs from the approved repository version | Stop the run and notify Model Risk Management |

## Common incidents

### Source data arrives late

**Symptom:** The run can't start on business day 2

**Response:** Agree a revised calendar with Finance and Credit Risk. If the delay passes business day 4, use the contingency timeline approved by the Chief Financial Officer.

### Scenario run slows

**Symptom:** Calculation takes twice as long

**Response:** Check cluster capacity with Infrastructure and Cloud, scale and rerun only the incomplete scenarios.

### Unexpected allowance movement

**Symptom:** Results shift sharply

**Response:** This may be a data issue or a real change. Credit Risk and Finance review before results go to Ledgerline; never adjust model outputs directly.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Provision on-call.
2. **Provision application support.** First technical response. Works the runbook steps and tells Finance as soon as a run date is at risk.
3. **Third line.** The in-house development team with the Head of Data and Analytics (including AI) as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, outside business days 1 to 7. Model changes follow the model change procedure and need Model Risk Management's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Provision System Overview* needs the owner of the connected system as an approver.
