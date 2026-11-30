---
title: "Change Approval and the Change Advisory Board"
id: sop-change-advisory-board
division: technology
classification: internal
doc_type: sop
owner: "Head of IT Service Management"
version: "3.5"
effective: 2026-06-30
review: 2027-06-30
summary: "How a production change is raised, risk-rated, reviewed, approved at the Change Advisory Board, implemented and closed, including standard and emergency changes."
systems: [service-desk, devops]
policies: [change-mgmt-standard, sdlc-standard]
refers_to: [cab-terms-of-reference]
related: [change-mgmt-standard, cab-terms-of-reference, sop-major-incident-management, technology-it-service-management-procedure, sdlc-standard]
---

# Change Approval and the Change Advisory Board

## Purpose

This procedure turns the *Technology Change Management Standard* into daily practice. It tells change owners what to submit, tells reviewers what to check and sets out how the Change Advisory Board (CAB) reaches a decision.

## Scope

Every change to production technology in Deckhand, including infrastructure, applications, configuration, data fixes and vendor-hosted services the bank controls. It does not cover changes in non-production environments.

## Roles

| Role | Responsibility |
|---|---|
| Change owner | Writes the record, test evidence, implementation and rollback plans |
| Independent technical reviewer | Reviews tier 1 and tier 2 normal changes |
| Change manager | Checks quality of records, schedules them and presents at CAB |
| CAB chair (Head of IT Service Management) | Runs the meeting and breaks ties |
| CAB members | Approve or reject normal changes (see the *Change Advisory Board: Terms of Reference*) |
| Emergency approver | The delegate of the Chief Operating and Technology Officer on call |
| Release manager | Coordinates deployment windows |

## Trigger

Anyone who wants to alter production. Shipwright pipelines create the record automatically for pipeline-based deployments and attach test evidence.

## Procedure

1. **Create the record.** The change owner opens a change in Deckhand, links the service and its resilience tier, and chooses the type: standard, normal or emergency.
2. **Rate the risk.** Deckhand scores risk from system tier, blast radius, novelty and reversibility. The change manager can raise the rating, not lower it.
3. **Attach evidence.** The change owner attaches test evidence from a production-like environment, an implementation plan with named people and times, a tested rollback and the communications to affected teams.
4. **Standard changes.** If a pre-approved template applies, the peer reviewer approves in Deckhand and the change is scheduled. Templates are approved by the CAB once and reviewed yearly.
5. **Normal changes: independent review.** For tier 1 and tier 2 systems, an independent technical reviewer examines the plan, testing and rollback and records a decision. Configuration-only changes to tier 1 systems are reviewed the same way. Minimum lead times and review requirements are in the CAB's schedule of requirements, held in its confidential minutes.
6. **Prepare the agenda.** The change manager checks completeness and publishes the agenda two working days before each weekly meeting. Incomplete records are returned to the owner.
7. **Decide.** CAB members approve, approve with conditions, defer or reject each change. Decisions and conditions are recorded in Deckhand. The change owner cannot be the sole approver of their own change.
8. **Check the calendar.** The release manager checks the change calendar. During a freeze period only emergency changes and approved exceptions proceed. Freeze dates are published in the change calendar each year.
9. **Implement.** The change owner implements in the approved window, records start and end times, and confirms the checks in the plan. If a check fails, the change is rolled back.
10. **Emergency changes.** To restore service or fix an exploited vulnerability, the change owner calls the emergency approver, who may approve verbally and record the decision. The change is documented in full within one working day.
11. **Review.** Failed, rolled back and emergency changes get a post-implementation review within five working days. Lessons go to the problem manager.
12. **Close.** The change owner closes the record with the outcome. The change manager audits a sample of closed records each month.

## Controls

- No production change without a Deckhand record.
- Separation of duties: the author cannot be the sole approver or the sole implementer into production.
- Pipelines block deployments with no approved change linked.
- Monthly report to the Technology and Cyber Risk Committee: failure rate, emergency share and record quality.

## Exceptions and escalation

An exception to evidence or lead-time requirements needs the CAB chair's approval and a Chief Operating and Technology Officer delegate for tier 1 systems, with a stated reason and expiry. A change that goes ahead without a record is treated as an incident and is reported to the Head of IT Service Management the same day.

## Records

Records, approvals and review results are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Change failure rate; emergency change share; records returned for quality; changes implemented in the approved window; reviews completed on time.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.4 | 2025-07-07 | Added pipeline-created records | Head of IT Service Management |
| 3.5 | 2026-06-30 | Aligned with the revised standard | Chief Operating and Technology Officer |
