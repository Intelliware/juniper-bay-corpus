---
title: "Employee Life Event Processing Procedure"
id: hr-hr-operations-procedure
division: hr
classification: internal
doc_type: procedure
owner: "Head of HR Operations"
version: "3.1"
effective: 2026-04-27
review: 2027-04-27
summary: "How hires, transfers, leaves and exits are entered in Crewlist and flow to Payline and access systems."
systems: [crewlist, payroll, recruit, helm-iam]
policies: [background-screening]
refers_to: [hr-hr-operations-overview]
related: [hr-hr-operations-overview, hr-talent-acquisition-procedure, hr-employee-relations-procedure, hr-total-rewards-compensation-and-benefits-procedure]
---

# Employee Life Event Processing Procedure

## Purpose

Every change in an employee's circumstances (hire, transfer, promotion, leave, return, termination) is a life event that must be recorded accurately in Crewlist, because pay, benefits, access and reporting all follow from the record. This procedure sets out how each event is processed.

## Roles

| Role | Responsibility |
|---|---|
| People leader | Initiates events in the manager view of Crewlist |
| HR business partner | Approves events that need HR approval, such as changes in job level |
| Service Centre agent | Validates and completes events |
| Payroll operations | Confirms payroll effects and runs Payline |
| Data steward | Monitors quality and interfaces |
| Identity team (Technology) | Adjusts access in Helm from Crewlist attributes |

## Steps

1. **Initiate.** The people leader enters the event in Crewlist with the effective date and supporting information. New hire events arrive from Signal Hill automatically after the pre-start checks are met.
2. **Approve.** Events with pay or job level effects route to the approver defined in the workflow. Limits that apply to compensation changes are those in the compensation schedule; HR Operations does not override them.
3. **Validate.** A Service Centre agent checks the event for completeness: dates, legal entity, location, tax jurisdiction, cost centre and manager. Incomplete events go back to the initiator within one business day.
4. **Complete.** The agent completes the event. For hires, the agent confirms background screening status, right to work and signed documents under the *Background Screening Standard*.
5. **Pass to payroll.** Crewlist sends the change to Payline on the nightly interface. Payroll operations reviews the exceptions report before each payroll cut-off.
6. **Update access.** Crewlist sends attribute changes to Helm. Leavers lose access on the effective date and time of exit; leaver events entered late are phoned through to the Identity team for immediate removal.
7. **Confirm.** The data steward checks the event next day for interface errors; the Service Centre contacts the employee where a pay impact is expected.
8. **Reconcile.** Each month Payroll operations reconciles headcount in Crewlist and Payline and the data steward investigates differences.

## Controls

- Retroactive events beyond the previous pay period need the approval of the Head of HR Operations.
- Late termination events are reported weekly, with the cause and the manager's division.
- The person who enters an event cannot approve it; HR Operations staff cannot change their own record.
- Interface failures are logged as incidents, and payroll will not run on stale data.
- Personal information is handled under the *Enterprise Privacy Policy*, and records are kept under the *Records Management and Retention Policy*.

## Metrics

HR Operations tracks event timeliness, payroll error rates and the number of retroactive changes. Targets are set in HR's confidential quarterly reviews.
