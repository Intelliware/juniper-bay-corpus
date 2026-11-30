---
title: "ACSS Gateway Operations Runbook"
id: acss-gateway-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-06-03
review: 2027-06-03
summary: "How to run ACSS Gateway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [acss-gateway, current, tidewater, image-clearing]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [acss-gateway-recovery-plan]
related: [acss-gateway-system-overview, acss-gateway-recovery-plan, current-system-overview, tidewater-system-overview, image-clearing-system-overview]
---

# ACSS Gateway Operations Runbook

## Purpose and scope

ACSS Gateway exchanges EFT and cheque item files with Payments Canada's batch clearing system. This runbook covers the exchange windows, file validation, returns and the settlement reconciliation.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *ACSS Gateway Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *ACSS Gateway System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm every incoming file from the prior day was received, validated and posted, and that none is in a quarantine folder.
2. Check that the morning outgoing exchange was acknowledged by Payments Canada.
3. Verify control totals match between Current, ACSS Gateway and the settlement confirmation.
4. Review the returns report for any single payer or originator with an unusual return count.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 02:00 | Outgoing EFT file build from Current |
| 03:30 | Outgoing file transmission to Payments Canada (first exchange) |
| 07:00 | Incoming files received and validated |
| 08:30 | Posting of incoming items to Tidewater |
| 13:00 | Second exchange window (same-day EFT) |
| 17:00 | Settlement confirmation and control-total reconciliation |
| 19:00 | Returns file generation |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Exchange deadline risk | Outgoing file not transmitted 20 minutes before the exchange cut-off | Page Application Engineering; check Current's EFT queue and validation tier |
| Control total mismatch | Item count or amount differs from the settlement confirmation | Quarantine the file, do not post, and open a priority 2 incident with Payments Operations |
| File rejected by Payments Canada | Structural or signature rejection | Check the validation log, rebuild and resend before cut-off with a second reviewer |
| Missing incoming file | Expected file absent 30 minutes after its slot | Call the Payments Canada clearing desk and notify EFT and Clearing |

## Common incidents

### File fails structural validation

**Symptom:** Incoming file lands in quarantine with a header error

**Response:** Confirm the header with the clearing desk, request a resend and tell EFT and Clearing that posting will be late. Do not edit the file.

### Rebuilt outgoing file after a Current outage

**Symptom:** A first-exchange file missed because Current's queue was down

**Response:** Rebuild from the recovered queue, check control totals with Payments Operations and send in the second exchange window if the first was missed.

### Return spike for one originator

**Symptom:** A single originator accounts for a large share of returns

**Response:** Notify EFT and Clearing and the Fraud Operations liaison; do not suppress the returns.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the ACSS Gateway on-call.
2. **ACSS Gateway application support.** First technical response. Works the runbook steps and holds files that fail control checks.
3. **Third line.** The in-house development team with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, with no changes in the three business days before a Payments Canada rule release or at month-end. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *ACSS Gateway System Overview* needs the owner of the connected system as an approver.
