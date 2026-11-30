---
title: "Sextant Operations Runbook"
id: "sextant-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.4"
effective: 2026-04-09
review: 2027-04-10
summary: "How to run Sextant: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["sextant", "bayline", "fathom", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["sextant-recovery-plan"]
related: ["sextant-system-overview", "bayline-system-overview", "fathom-system-overview", "anchor-system-overview", "incident-mgmt-standard"]
---

# Sextant Operations Runbook

## Purpose and scope

Sextant keeps the bank's collateral and security records: property valuations, PPSA registrations, lien positions and renewal tracking for retail and commercial lending.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Sextant Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Sextant System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight registration batch to the provincial registries was accepted.
2. Check the valuation updates loaded.
3. Review expiring registrations over the next 60 days.
4. Confirm the Bayline and Fathom feeds ran.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 22:00 | Registration batch to registries |
| 23:30 | Registry acknowledgements load |
| 02:00 | Valuation updates |
| 04:00 | Feed to Bayline and Fathom |
| Weekly | Expiry report |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Registration rejected | Any rejection from a registry | Collateral Operations reviews and resubmits |
| Feed to lending systems failed | Feed to Bayline or Fathom missing | Rerun and notify lending operations |
| Registry connection error | Connection to a registry fails | Check the certificate and network path |

## Common incidents

### Registration rejected

**Symptom:** A registry returns an error

**Response:** Correct the debtor name or serial number and resubmit; log the reason.

### Valuation not loaded

**Symptom:** A property has no current value

**Response:** Reload the valuation file and notify the underwriter.

### Registration expiry missed

**Symptom:** A registration lapsed

**Response:** Raise an operational risk event and re-register.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Sextant on-call.
2. **Sextant application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday evening; no changes during the registry's own maintenance weekends. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Sextant System Overview* needs the owner of the connected system as an approver.
