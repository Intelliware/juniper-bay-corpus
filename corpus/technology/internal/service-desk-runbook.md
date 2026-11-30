---
title: "Deckhand Operations Runbook"
id: service-desk-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of IT Service Management"
version: "4.0"
effective: 2026-01-27
review: 2027-01-27
summary: "How to run Deckhand: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [service-desk, lookout, helm-iam, bcm-tool]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [service-desk-recovery-plan]
related: [service-desk-system-overview, service-desk-recovery-plan, lookout-system-overview, helm-iam-system-overview, bcm-tool-system-overview]
---

# Deckhand Operations Runbook

## Purpose and scope

Deckhand is the bank's IT service management platform, hosted by the vendor. This runbook covers the bank's side of operation: workflow and integration health, the configuration database discovery, the manual fallback and vendor incidents.

This runbook is for the service desk, the operations on-call and the IT Service Management support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Deckhand Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Deckhand System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the platform is reachable and the single sign-on integration is working.
2. Check that discovery jobs ran and that the configuration database variance report is within threshold.
3. Review integration queues from Lookout and Helm for stuck messages.
4. Check the vendor's status notices and the week's planned maintenance.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Ticket and workflow processing (vendor) |
| 01:00 | Infrastructure discovery job |
| 03:00 | Configuration item reconciliation |
| 06:30 | Daily priority 1 and 2 report to the incident managers |
| Weekly (Wed) | Change Advisory Board pack preparation |
| Monthly | Service level and resilience report |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Platform unavailable | Synthetic login check fails for 3 minutes | Check the vendor status page; invoke the manual incident log and tell the service desk lead |
| Integration queue growth | Messages stuck for more than 15 minutes | Restart the integration worker; check credentials and certificates |
| Discovery variance | Discovered items differ from the record above threshold | Open a data quality task with the owning infrastructure team |
| Email approvals backlog | Emergency change approvals pending beyond 30 minutes | Notify the Change Advisory Board chair |

## Common incidents

### Vendor outage

**Symptom:** Staff can't open or update tickets

**Response:** Switch to the manual incident log, tell all on-call teams the temporary channel and record the incident later once the platform is back.

### Single sign-on failure to Deckhand

**Symptom:** Users receive an identity error

**Response:** Check the Helm federation metadata and certificate; the platform's local break-glass administrator account is used only to fix the configuration.

### Corrupt configuration data after a discovery run

**Symptom:** Many items marked retired

**Response:** Stop the discovery job, restore from the previous snapshot through the vendor and review the discovery filters.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Deckhand on-call.
2. **Deckhand application support.** First technical response. Works the runbook steps and raises a vendor case under the service agreement.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of IT Service Management as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Bank-side configuration changes on Wednesday between 18:00 and 20:00 Eastern; vendor releases follow the vendor's calendar and are previewed in the test instance a week ahead. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Deckhand System Overview* needs the owner of the connected system as an approver.
