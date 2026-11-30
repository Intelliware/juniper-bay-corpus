---
title: "Switchyard Operations Runbook"
id: switchyard-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-08-04
review: 2027-08-04
summary: "How to run Switchyard: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [switchyard, cardinal, atm-fleet, tidewater, beacon, acquirer-host]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [switchyard-recovery-plan]
related: [switchyard-system-overview, switchyard-recovery-plan, cardinal-system-overview, atm-fleet-system-overview, tidewater-system-overview]
---

# Switchyard Operations Runbook

## Purpose and scope

Switchyard authorizes card and debit transactions in under a second. This runbook covers the network links, the decision and stand-in tiers, the settlement files and the key and cryptogram routines.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Switchyard Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Switchyard System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm every card network link is up on both sides of the active pair.
2. Review yesterday's approval rate and average response time against the trailing average.
3. Check that all settlement files were produced and acknowledged.
4. Confirm the stand-in limit table matches the approved version.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Authorization processing, all day, every day |
| 01:00 | Clearing and settlement file generation for the card networks |
| 02:30 | Reconciliation with Cardinal and Tidewater |
| 03:30 | Fee and interchange file to Anchor |
| 04:00 | Key rotation checks and certificate sweep |
| Monthly | Stand-in limit review with Card Issuing Processing |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Network link down | A card network link down for 60 seconds | Check the paired link, switch traffic, page the network operations desk |
| Approval rate drop | Approval rate drops more than 5 points below baseline for 10 minutes | Check recent rule changes and back-end health; roll back the last rule release if it correlates |
| Stand-in active | Stand-in tier approving for more than 5 minutes | Identify the unresponsive back-end system and page its on-call |
| Response time | Median authorization above 350 milliseconds for 5 minutes | Check the decision tier and Beacon latency |

## Common incidents

### Declines rising after a rule release

**Symptom:** Genuine clients report declines at point of sale

**Response:** Compare with the last rule release and roll it back through the emergency change path; tell the Head of Card Issuing Processing.

### Back-end system not answering

**Symptom:** Stand-in tier approving cards

**Response:** Check Cardinal or Tidewater. Confirm the stand-in limits are in force and track the exposure for reconciliation after recovery.

### Cryptogram verification errors

**Symptom:** A specific terminal type produces failures

**Response:** Check the module health and terminal profile; raise to the vendor if profile loading failed.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Switchyard on-call.
2. **Switchyard application support.** First technical response. Works the runbook steps and is the sole group allowed to change stand-in limits during an incident, under approval.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Tuesday between 01:00 and 04:00 Eastern, a quiet period for card traffic. No changes in the week before a major shopping holiday, and no rule changes without the Head of Card Issuing Processing's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Switchyard System Overview* needs the owner of the connected system as an approver.
