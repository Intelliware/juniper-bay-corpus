---
title: "Wharf Operations Runbook"
id: acquirer-host-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-04-09
review: 2027-04-09
summary: "How to run Wharf: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [acquirer-host, switchyard, anchor, beacon]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [acquirer-host-recovery-plan]
related: [acquirer-host-system-overview, acquirer-host-recovery-plan, switchyard-system-overview, anchor-system-overview, beacon-system-overview]
---

# Wharf Operations Runbook

## Purpose and scope

Wharf is the merchant acquiring platform, hosted by the vendor. This runbook covers the bank's side of operation: vendor links, authorization monitoring, settlement files, chargebacks and the escalation of vendor incidents.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Wharf Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Wharf System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the dedicated links to the vendor are up and that authorization response times are normal.
2. Check the settlement file from the vendor arrived and its control totals agree with the Anchor postings.
3. Review terminals offline for more than 24 hours with Merchant Services.
4. Review the vendor's status page and incident notices.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Merchant authorization processing |
| 01:30 | Daily merchant settlement calculation (vendor) |
| 03:00 | Settlement file to the bank; payment instructions to Tidewater and Anchor |
| 07:00 | Chargeback and dispute file intake |
| Weekly (Mon) | Merchant statement run |
| Monthly | Interchange and fee reconciliation with Finance |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Vendor link down | Either dedicated link down for 2 minutes | Switch to the second link, page Infrastructure and Cloud and raise a vendor incident |
| Settlement file late | File not received by 04:00 | Contact the vendor operations desk and warn Payments Operations that merchant payments will be delayed |
| Terminal error rate | More than 2 percent of terminals report host errors | Check the vendor status, then Switchyard |
| Merchant risk alert | Beacon raises a merchant velocity alert | Route to Fraud Operations |

## Common incidents

### Settlement short against Anchor

**Symptom:** Settlement control totals differ from the ledger

**Response:** Hold the payment instruction, send the file to Finance Operations and request a corrected file from the vendor.

### Vendor outage

**Symptom:** Terminals show host unavailable

**Response:** Confirm with the vendor, tell Merchant Services to brief merchants with the approved message and track the vendor's recovery against the contract targets.

### Chargeback file rejected

**Symptom:** Dispute file fails validation

**Response:** Compare with the vendor's last file format notice; ask for a resend and hold chargeback deadlines for affected merchants.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Wharf on-call.
2. **Wharf application support.** First technical response. Works the runbook steps and opens the vendor incident under the service agreement.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Vendor releases occur in the vendor's calendar on the third Sunday of the month. Bank-side changes to links or configuration use Sunday 01:00 to 05:00 Eastern. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Wharf System Overview* needs the owner of the connected system as an approver.
