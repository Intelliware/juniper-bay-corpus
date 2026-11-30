---
title: "Mariner KYC Operations Runbook"
id: kyc-hub-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-03-03
review: 2027-03-03
summary: "How to run Mariner KYC: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [kyc-hub, lighthouse, undertow, verity, compass, fathom]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [kyc-hub-recovery-plan]
related: [kyc-hub-system-overview, kyc-hub-recovery-plan, lighthouse-system-overview, undertow-system-overview, verity-system-overview]
---

# Mariner KYC Operations Runbook

## Purpose and scope

Mariner KYC holds client due diligence records and runs periodic reviews. This runbook covers the record service, the risk rating run, review scheduling and the data feeds from onboarding systems.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Mariner KYC Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Mariner KYC System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous night's risk rating run completed and the rating change count is within its normal band.
2. Check the queue of reviews that are due within 30 days and any past due.
3. Verify that onboarding events from Verity and Lighthouse were applied.
4. Review failed record writes by source.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:30 | Risk rating recalculation for clients with changed data |
| 03:00 | Review scheduling and task creation |
| 04:00 | Feeds to Lighthouse, Undertow and Fathom |
| 06:00 | Overdue review report to KYC Operations |
| Weekly (Mon) | Remediation backlog report |
| Monthly | Rating rule change window |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Rating run failure | Run not complete by 05:30 | Check the rating engine; branches see the previous rating, so tell KYC Operations |
| Record write errors | Write failure rate above 1 percent for 5 minutes | Check the record service and the database; failed writes are queued for retry |
| Feed lag | A downstream feed more than 2 hours late | Check Slipway queues and the receiving system |
| Overdue reviews | Overdue count above the service threshold | Notify Operations Centres and the Chief Anti-Money Laundering Officer's delegate |

## Common incidents

### Branch sees stale KYC status

**Symptom:** Staff see a rating that doesn't match the file

**Response:** Check the nightly feed to Lighthouse; if it failed, re-run it and ask the branch to hold decisions on affected clients until it completes.

### Duplicate client records

**Symptom:** Two KYC records for one client

**Response:** Do not merge in production; send the pair to KYC Operations for a controlled merge.

### Rating shift after a rule release

**Symptom:** Many clients rate higher

**Response:** Compare with the last release, check the rule version and, if erroneous, revert under emergency change; inform the AML Lead.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Mariner KYC on-call.
2. **Mariner KYC application support.** First technical response. Works the runbook steps and engages Compliance Systems for rating rule questions.
3. **Third line.** The in-house development team with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern. Rating rule releases are monthly and need approval by Compliance Systems. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Mariner KYC System Overview* needs the owner of the connected system as an approver.
