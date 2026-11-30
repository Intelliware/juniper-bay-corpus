---
title: "Disaster Recovery Test Execution"
id: sop-disaster-recovery-test
division: technology
classification: internal
doc_type: sop
owner: "Head of Technology Resilience"
version: "2.6"
effective: 2026-03-30
review: 2027-03-30
summary: "How disaster recovery tests are planned, approved, run, measured against recovery plans and closed with remediation."
systems: [bcm-tool, private-cloud, cloud-platform]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [service-availability-and-slo, service-availability-and-slo-parameters]
related: [bcm-standard, bcm-tool-system-overview, technology-technology-resilience-procedure, operational-resilience-framework, sop-major-incident-management]
---

# Disaster Recovery Test Execution

## Purpose

This procedure describes how Technology Resilience proves that systems can be recovered. It covers planning, running and measuring a test and closing the gaps it finds. It supports the *Business Continuity and Disaster Recovery Standard* and the expectations of OSFI on operational resilience and technology risk.

## Scope

Systems ranked by resilience tier in Lifeboat, hosted on Drydock (the private cloud in the two primary data centres) and Skyward (the public-cloud landing zone in two Canadian regions), and on the mainframe. Tests of business continuity plans for sites and people are separate.

## Roles

| Role | Responsibility |
|---|---|
| Resilience test manager | Plans the programme, runs each test |
| System owner | Approves scope; accountable for results |
| Technical recovery lead | Runs the recovery steps |
| Business representative | Validates business functions after recovery |
| Change manager | Checks change records and freeze periods |
| Head of Technology Resilience | Signs off the programme and results |
| Technology and Cyber Risk Committee | Receives results and overdue actions |

## Trigger and frequency

An annual programme is agreed each fiscal year with the Technology and Cyber Risk Committee. The *Business Continuity and Disaster Recovery Standard* sets how often each tier is tested. A test is also repeated after a failed test, a significant architectural change or an actual recovery event.

## Before you start

You need the system's confidential recovery plan, which holds its recovery objectives and the last test result; the current dependency map in Lifeboat; the service availability measures; and a change window.

## Procedure

1. **Build the programme.** The resilience test manager lists systems by tier, last test date and risk, and proposes the annual calendar. The Head of Technology Resilience approves it.
2. **Plan each test.** The manager writes a test plan in Lifeboat with scope, scenario, success criteria taken from the recovery plan, data to be used, roles, a timeline and the abort conditions.
3. **Get approval.** The system owner and the change manager approve the plan and the change record. Tests are not scheduled in freeze periods.
4. **Brief and prepare.** The test manager runs a readiness meeting at least two weeks before the test and confirms access, backups, runbooks and communications. Dependent systems' owners are told.
5. **Check the starting state.** On the day, the technical recovery lead confirms backups and replication are healthy and takes a baseline of key counts.
6. **Execute.** The technical recovery lead runs the scenario, for example loss of a data centre or of a cloud region, following the plan. The test manager records start times, events and decisions in Lifeboat.
7. **Stop if needed.** The test manager halts the test if there is any risk to live service and records why. Production is never put at risk to complete a test.
8. **Validate.** The business representative runs agreed transactions and reconciliations. The technical lead checks data integrity against the baseline.
9. **Measure.** The test manager compares measured recovery time and data loss to the objectives in the system's recovery plan and records the result as met, missed or not tested. The objectives are not repeated in this document.
10. **Fail back.** The team returns operations to the normal site or region and verifies that services and data are consistent.
11. **Report.** Within ten business days the test manager issues a report with results, issues and actions. The system owner and the Head of Technology Resilience sign it.
12. **Remediate and retest.** Each gap becomes an action in Lifeboat with an owner and date. Missed objectives need a retest or an accepted risk approved by the Chief Operating and Technology Officer's delegate.

## Controls

- Success criteria come from the approved recovery plan; they cannot be changed after the test starts.
- Test results are reviewed by someone who did not run the test.
- Quarterly report of overdue actions and untested systems to the Technology and Cyber Risk Committee.
- Results feed the service availability and resilience measures in the *Service Availability, SLOs and Error Budgets* methodology; its parameter schedule holds the thresholds.

## Exceptions and escalation

A system that cannot be tested in the year needs a written deferral from the Head of Technology Resilience and the system owner, with the compensating review. More than one deferral in a row goes to the Chief Operating and Technology Officer. Any test that causes a production incident follows *Major Incident Management*.

## Records

Plans, logs, reports and sign-offs are retained in Lifeboat under the *Records Management and Retention Policy*.

## Service levels and measures

Tests completed against plan; percentage of tier 1 systems meeting their objectives in the last test; actions closed by due date.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.5 | 2025-04-07 | Added abort conditions | Head of Technology Resilience |
| 2.6 | 2026-03-30 | Added cloud region scenarios | Chief Operating and Technology Officer |
