---
title: "Employee Exit and Access Removal"
id: sop-employee-exit
division: hr
classification: internal
doc_type: sop
owner: "Head of HR Operations"
version: "2.7"
effective: 2026-05-04
review: 2027-05-04
summary: "How resignations and terminations are processed, with same-day access removal, final pay, vacation payout and the record of employment."
systems: [crewlist, helm-iam, payroll]
policies: [access-control-standard, records-retention]
refers_to: [vacation-and-leave-accrual, vacation-and-leave-accrual-parameters]
related: [hr-hr-operations-procedure, hr-employee-relations-procedure, sop-new-hire-onboarding, sop-payroll-run, access-control-standard]
---

# Employee Exit and Access Removal

## Purpose

This procedure makes sure that when a person leaves Juniper Bay, their access ends when their employment does, they are paid correctly and on time, bank property and information come back, and the right records are issued.

## Scope

Resignations, terminations with or without cause, retirements and end of fixed terms for employees in Canada. Death in service and the pension option statements are handled by Total Rewards. Contractor exits follow the contract owner's offboarding checklist.

## Roles

| Role | Responsibility |
|---|---|
| People leader | Submits the exit event, recovers assets, arranges handover |
| HR business partner | Advises on notice and entitlements; consulted on every involuntary exit |
| Employee Relations | Approves involuntary exits and reviews severance against the compensation schedule |
| HR Operations exit specialist | Processes the event in Crewlist, final pay inputs and the record of employment |
| Payroll operations | Calculates and pays final pay in Payline |
| Identity team | Removes access in Helm |
| Physical Security | Collects passes and disables building access |

## Trigger

A resignation received in writing, a termination decision, or a contract end date. Involuntary exits are planned with Employee Relations before they are communicated.

## Procedure

1. **Record the exit.** The people leader submits the exit event in Crewlist with last working day, reason code and notice. Resignations are entered the day they are received. Involuntary exits are entered after Employee Relations approves.
2. **Set the access removal time.** The exit specialist sets the exact date and time. For involuntary exits, and for roles with privileged or client-data access, removal is set to the time the conversation starts.
3. **Remove access.** Crewlist sends the leaver attribute to Helm, which disables the account, ends single sign-on sessions and revokes remote and privileged entitlements at the set time. The Identity team confirms by ticket in Deckhand the same day.
4. **Retrieve assets.** The people leader collects the laptop, phone, pass and cards. Physical Security deactivates the pass through Bearings. Missing items are logged as security events.
5. **Hand over.** The people leader reassigns work, records and mailbox access. Mailbox forwarding is set for a defined period only.
6. **Calculate final pay.** Payroll operations calculates earnings to the last day, accrued unused vacation, any lieu entitlement and statutory termination pay using the *Vacation and Leave Accrual* methodology and the current *Vacation and Leave Accrual: Parameter Schedule*. Severance is calculated only as approved by Employee Relations under the *Compensation Policy*.
7. **Review and pay.** A second payroll analyst reviews every final pay calculation. Payment goes out in the next pay run, or in an off-cycle run where the statutory timing requires it.
8. **Issue the record of employment.** The exit specialist submits the record of employment electronically within five calendar days of the interruption of earnings, and gives a copy to the employee.
9. **Close benefits and pension.** Total Rewards sends benefits continuation and pension options statements.
10. **Exit interview.** HR Operations offers a voluntary interview and records themes without personal detail for workforce reporting.
11. **Confirm closure.** The exit specialist checks the Helm confirmation, final pay and record of employment and closes the event.

## Controls

- Access removal is time-stamped and reconciled each week: HR Operations compares Crewlist leavers to active Helm accounts and reports any account still active to the Head of Cyber Security.
- Maker-checker on every final pay calculation.
- Involuntary exits cannot be entered without an Employee Relations approval reference.
- Late exit events are reported monthly with the cause.

## Exceptions and escalation

An account active after the exit time is an incident: the Identity team removes it at once and the Head of HR Operations notifies the Head of Cyber Security within one business day. Disputes about final pay go to the Head of Total Rewards. A legal challenge or a hold request is referred to Legal; see *Litigation Hold*.

## Records

Exit forms, calculations, the record of employment and asset return evidence follow the *Records Management and Retention Policy*.

## Service levels and measures

Access removed at the set time; final pay on time; records of employment within the statutory limit; exits with a reconciled device return.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.6 | 2025-05-05 | Added weekly leaver-to-account reconciliation | Head of HR Operations |
| 2.7 | 2026-05-04 | Clarified timing for involuntary exits | Head of HR Operations |
