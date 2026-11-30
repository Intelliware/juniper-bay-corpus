---
title: "Bi-Weekly Payroll Run"
id: sop-payroll-run
division: hr
classification: internal
doc_type: sop
owner: "Head of HR Operations"
version: "4.0"
effective: 2026-01-12
review: 2027-01-12
summary: "The bi-weekly cycle from cut-off through pre-payroll review, funding, payment, general ledger posting and remittances."
systems: [payroll, crewlist, anchor]
policies: [compensation-policy, access-control-standard]
refers_to: [hr-hr-operations-procedure, payroll-recovery-plan]
related: [hr-hr-operations-procedure, sop-employee-exit, sop-annual-incentive-cycle, payroll-system-overview, anchor-runbook]
---

# Bi-Weekly Payroll Run

## Purpose

This procedure describes how employees are paid every second Thursday through Payline. It makes sure pay is accurate, funded, approved by someone other than the preparer, posted correctly to Anchor and that deductions are remitted to the right authorities.

## Scope

All employees in Canada on the bi-weekly calendar. Off-cycle runs for final pay or corrections follow the same controls with a single-employee scope. Pay for the US workforce follows a separate calendar in the same system.

## Roles

| Role | Responsibility |
|---|---|
| Payroll analyst | Prepares each run, works the exceptions |
| Payroll team lead | Reviews and approves the run |
| Head of HR Operations | Releases the run; approves variances over tolerance |
| Total Rewards | Provides incentive and allowance files |
| Finance (General Accounting) | Receives the journal and funds the payroll account |
| Treasury Operations | Releases the funds file |
| Payline vendor support | Responds on platform faults |

## Trigger and calendar

The run starts on the Wednesday of the week before pay day, when Crewlist cut-off falls at 17:00 ET. Pay day is Thursday. Calendars are published each November for the fiscal year and in the HR calendar on The Dock.

## Before you start

Check that the Crewlist to Payline nightly interface completed, that the tax table updates for the period are loaded and tested, and that the incentive or allowance files, if any, have approved evidence from Total Rewards.

## Procedure

1. **Close the period.** At cut-off Crewlist locks changes for the period. Late items go to the next run unless they are corrections approved by the team lead.
2. **Run pre-payroll.** The payroll analyst starts the pre-payroll calculation in Payline the next morning, the Thursday before pay week, and saves the output.
3. **Work the exceptions.** The analyst reviews the exceptions report: new hires, exits, negative net pay, changes to bank details, retroactive items and unusual overtime. Each line is cleared or corrected with a note.
4. **Compare to prior period.** The analyst compares gross pay and headcount to the previous run. Differences over the variance tolerance set by the Head of HR Operations are explained in writing.
5. **Load additions.** Approved incentive, allowance and taxable benefit files from Total Rewards are uploaded. The file totals must equal the approval evidence.
6. **Review.** The payroll team lead reviews the exceptions, variance note and file totals, and approves the run in Payline. The preparer cannot approve.
7. **Produce the funding summary.** Payline creates the net pay, source deductions and employer contribution totals. The analyst sends the summary to Treasury Operations and Finance.
8. **Release.** The Head of HR Operations or delegate releases the run on Tuesday. Payline creates the payment file and sends it over the secured channel to the payments platform for processing.
9. **Confirm payment.** The analyst confirms the file totals match the payment receipt and that rejected items, if any, are re-issued the same day.
10. **Post to the ledger.** Payline sends the journal to Anchor on pay day; General Accounting confirms it posted and clears any suspense.
11. **Remit.** Deductions and employer contributions are remitted to tax and benefit authorities and to benefit and pension providers by their due dates, using the remittance report from Payline.
12. **Publish statements.** Pay statements appear in Crewlist self-service on pay day.

## Controls

- Preparer and approver are different people in Payline; the system enforces it.
- Changes to bank details are held for call-back verification before first use.
- A run is not released if the exception report has uncleared items.
- Monthly reconciliation of Payline to Anchor payroll accounts, and of headcount between Crewlist and Payline.
- Quarterly access review of Payline roles through Helm.

## Exceptions and escalation

If an employee is underpaid, the analyst starts an off-cycle payment, approved by the team lead, within one business day of discovery. If the Payline platform fails before release, the Head of HR Operations declares a payroll incident in Deckhand and informs Treasury Operations; recovery follows the *Payline Disaster Recovery and Resilience Plan*, used by the incident manager. Overpayments are recovered under the policy on recoveries with the employee's agreement.

## Records

Run reports, approvals, journals and remittance evidence are retained under the *Records Management and Retention Policy*. Year-end slips are produced by the end of February.

## Service levels and measures

Payroll accuracy by run; on-time payment; off-cycle payments as a share of employees paid; remittances on time; exception items open at release (target zero).

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.9 | 2025-01-13 | Added bank-detail call-back control | Head of HR Operations |
| 4.0 | 2026-01-12 | Reordered review and funding steps | Chief Human Resources Officer |
