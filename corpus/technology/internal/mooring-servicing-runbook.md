---
title: "Mooring Servicing Operations Runbook"
id: "mooring-servicing-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-08-04
review: 2027-08-05
summary: "How to run Mooring Servicing: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["mooring-servicing", "bayline", "tidewater", "anchor", "salvage"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["mooring-servicing-recovery-plan"]
related: ["mooring-servicing-system-overview", "bayline-system-overview", "tidewater-system-overview", "anchor-system-overview", "incident-mgmt-standard"]
---

# Mooring Servicing Operations Runbook

## Purpose and scope

Mooring Servicing services the bank's mortgage book after funding: scheduled and prepaid payments, renewals, property-tax collection and remittance, and default management hand-offs.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Mooring Servicing Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Mooring Servicing System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous night's payment application finished and that the control totals match the Tidewater debit file.
2. Check the renewal offer run produced its expected volume for the 120-day window.
3. Review the property-tax remittance queue for municipal deadlines in the next five days.
4. Confirm the default feed to Salvage was delivered.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 22:00 | Payment file load from Tidewater |
| 22:45 | Payment application and interest |
| 00:30 | Renewal and maturity processing |
| 01:30 | Property-tax remittance extracts |
| 02:30 | General-ledger extract to Anchor |
| 04:30 | Online regions reopen |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Payment file missing | Not received by 22:30 | Ask Tidewater operations to resend through Slipway |
| Batch abend | Any abend | Restart from checkpoint under the job card |
| Remittance deadline risk | Unsent remittance within 24 hours of a municipal deadline | Escalate to Mortgage Operations management |

## Common incidents

### Prepayment not recognized

**Symptom:** A client's prepayment missing from the loan balance

**Response:** Confirm the payment reached Tidewater. If so, apply it manually through the servicing transaction and record the reason code.

### Renewal offers not generated

**Symptom:** Offers short against the expected volume

**Response:** Check the maturity selection parameters, rerun the run for missing accounts and notify Lighthouse owners.

### Tax remittance rejected

**Symptom:** A municipality returns a file

**Response:** Review the rejection code, correct the property record and resend; track it in Deckhand.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Mooring Servicing on-call.
2. **Mooring Servicing application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, with the Bedrock environment; vendor releases are scheduled twice a year. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Mooring Servicing System Overview* needs the owner of the connected system as an approver.
