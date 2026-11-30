---
title: "Payline Operations Runbook"
id: payroll-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-03-17
review: 2027-03-17
summary: "How to run Payline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [payroll, crewlist, anchor, current]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [payroll-recovery-plan]
related: [payroll-system-overview, payroll-recovery-plan, crewlist-system-overview, anchor-system-overview, current-system-overview]
---

# Payline Operations Runbook

## Purpose and scope

Payline runs payroll for Canadian and US employees and is hosted by the vendor. This runbook covers the pay cycle, the data feeds, deposit files, remittances and vendor incidents.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Payline Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Payline System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm that any inbound feed from Crewlist scheduled for the day arrived and passed validation.
2. On pay-cycle days, check each stage against the calendar and its sign-off.
3. Review the exception report of employees with unusual changes since the last cycle.
4. Check the vendor service status and open cases.

## Schedule

Employees are paid bi-weekly. Times are Eastern.

| Time | Job or event |
|---|---|
| Bi-weekly Monday | Crewlist data cut-off for the pay cycle |
| Bi-weekly Tuesday | Gross-to-net calculation and first review |
| Bi-weekly Wednesday | Payroll approval by HR Operations and Finance |
| Bi-weekly Thursday 06:00 | Direct deposit file to Current |
| Bi-weekly Thursday | Journal posting to Anchor |
| Monthly and year end | Remittances and tax slip production |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Feed validation failure | A Crewlist feed fails control totals | Hold the feed and ask Crewlist support to resend; tell HR Operations |
| Calculation overrun | Calculation not complete by its sign-off time | Escalate to the vendor and HR Operations; compress the review as agreed in the calendar |
| Deposit file rejected | Current or the bank rejects the file | Rebuild with the vendor and re-submit before the payment cut-off |
| Variance outside tolerance | Net pay total varies beyond tolerance from the prior cycle | HR Operations investigates before approval |

## Common incidents

### Crewlist feed late on cut-off day

**Symptom:** Payroll can't start the calculation

**Response:** Agree a revised cut-off with HR Operations, run an interim cycle only if the calendar allows and prepare a manual adjustment list.

### Deposit file fails after approval

**Symptom:** Employees at risk of missing pay

**Response:** Work with the vendor and Current to get a corrected file in the same-day EFT window; if that fails, use the emergency payment route approved by the Chief Financial Officer.

### Wrong deduction rates after a statutory update

**Symptom:** Many employees show an incorrect deduction

**Response:** Stop approval, ask the vendor to confirm the rate table version and run the calculation again.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Payline on-call.
2. **Payline application support.** First technical response. Works the runbook steps and opens a vendor case immediately for anything affecting a pay date.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Changes are not made in the three days before a pay date. Vendor statutory updates are applied in the vendor's calendar and tested in the bank's test environment first. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Payline System Overview* needs the owner of the connected system as an approver.
