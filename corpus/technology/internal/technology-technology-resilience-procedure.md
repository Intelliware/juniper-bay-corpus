---
title: "Disaster Recovery Test Planning and Execution Procedure"
id: "technology-technology-resilience-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Technology Resilience"
version: "2.4"
effective: 2026-04-06
review: 2027-04-06
summary: "How a technology disaster recovery test is planned, run and reported, and how failures are remediated."
policies: [bcm-standard, operational-resilience-framework]
related: [bcm-standard, tidewater-recovery-plan, technology-technology-resilience-overview, technology-incident-review-08]
---

# Disaster Recovery Test Planning and Execution Procedure

## Purpose

To prove that systems can be recovered within their documented objectives, and to learn from every test. It implements the testing requirement in the *Business Continuity and Disaster Recovery Standard*.

## Scope

Tier 1, tier 2 and tier 3 systems and their dependencies, including network, identity, integration and third parties.

## Roles

- **System owner:** accountable for the test and for the recovery plan.
- **Test lead (Technology Resilience):** plans and coordinates.
- **Technical teams:** execute recovery steps.
- **Business representative:** validates business function afterwards.
- **Independent observer (Operational Risk or Technology Audit):** records results.
- **Change manager:** approves test change windows.

## Steps

1. **Plan the year.** Technology Resilience proposes the annual plan from system tiers, last test dates and open findings. The Technology and Cyber Risk Committee endorses it.
2. **Scope the test.** Agree the scenario, systems, dependencies, data to be used, success criteria taken from the system's recovery plan, and the duration. Include application-layer connection and sign-in tests, not only infrastructure failover.
3. **Prepare.** Refresh the recovery plan and contact lists, confirm access, brief participants, and obtain change approval for the window. Define safe stop and abort criteria.
4. **Notify.** Inform dependent systems, Operations Centres and the service desk. Notify third parties where a supplier is part of the test.
5. **Execute.** Start the clock when the failure is declared. The test lead records timestamps, issues and deviations from the plan. The independent observer records the results.
6. **Validate.** The business representative runs agreed transactions and checks data consistency and integrity.
7. **Fail back and stand down.** Return to normal operations and confirm.
8. **Report.** Within ten working days, issue a report with timings, pass or fail against each objective, findings and recommended actions.
9. **Remediate and re-test.** Every failure or near miss creates an action with an owner and date. A system that fails its objective is re-tested once the fix is in place, with the re-test scheduled in the next quarter.
10. **Update the plan.** The system owner updates the recovery plan with the result and any changes.

## Controls and records

Test reports are filed in Deckhand against the system and reported quarterly to the Operational Risk Committee. Overdue tests and actions are escalated to the Chief Operating and Technology Officer.
