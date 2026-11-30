---
title: "Cardinal Operations Runbook"
id: "cardinal-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-04-07
review: 2027-04-08
summary: "How to run Cardinal: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["cardinal", "pilot", "switchyard", "beacon", "lighthouse", "anchor", "rewards-ledger"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["cardinal-recovery-plan"]
related: ["cardinal-system-overview", "pilot-system-overview", "switchyard-system-overview", "beacon-system-overview", "incident-mgmt-standard"]
---

# Cardinal Operations Runbook

## Purpose and scope

Cardinal issues and manages the bank's credit cards: accounts, the authorizations interface, statements, rewards balances and chargeback and dispute handling. It is a vendor package hosted by the vendor.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Cardinal Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Cardinal System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the end-of-day file from Cardinal arrived and the Anchor posting reconciles.
2. Check the authorization interface from Switchyard shows healthy and response times are normal.
3. Confirm the Rewards Ledger earn file loaded.
4. Review the vendor service dashboard for any maintenance or degradation notice.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 20:00 | Authorization cut-off and daily close at the vendor |
| 21:30 | Daily account and balance extract |
| 22:30 | Rewards earn file to Rewards Ledger |
| 23:30 | Posting file to Anchor |
| Cycle days | Statement run per cycle |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Authorization interface error | Error rate above threshold for 5 minutes | Page Card Platforms on-call; Switchyard stand-in applies if the interface is down |
| Daily file late | Not received by 02:00 | Contact the vendor operations desk under the service agreement |
| Statement cycle failure | Cycle not complete by its slot | Engage the vendor and Cards Operations |

## Common incidents

### Authorizations declined in error

**Symptom:** Clients report declines on valid transactions

**Response:** Check the interface to Switchyard and the vendor status. If the vendor is degraded, Switchyard stand-in handles authorization; do not change limits manually.

### Rewards points missing

**Symptom:** Earn file did not load

**Response:** Reload the file after validation; Rewards Ledger deduplicates by transaction id.

### Dispute backlog

**Symptom:** Chargeback files not accepted

**Response:** Check file format changes in the last vendor release and agree a resubmission with Cards Operations.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Cardinal on-call.
2. **Cardinal application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor's operations desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Vendor-led releases on the vendor's quarterly calendar; Juniper Bay interface changes on the Sunday window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Cardinal System Overview* needs the owner of the connected system as an approver.
