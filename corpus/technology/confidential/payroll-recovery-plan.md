---
title: "Payline Disaster Recovery and Resilience Plan"
id: payroll-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-01-30
review: 2027-01-30
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Payline."
systems: [payroll, crewlist, anchor, current]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [payroll-system-overview, payroll-runbook, anchor-recovery-plan, current-recovery-plan]
---

# Payline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Payline is recovered after the loss of its production environment or of a data centre or region. Payline is hosted by the vendor; the plan covers the vendor's recovery of the service and the bank's links, files and manual pay arrangements. It is a **confidential** document. Recovery objectives and test results are held here so that the *Payline System Overview* and *Payline Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Payline RTO (recovery time objective) | 191 minutes |
| Payline RPO (recovery point objective) | 3 hours 45 minutes |

The Payline RTO runs from the moment the incident manager declares a disaster to the point at which payroll can be calculated and a pay file produced for the next pay date. The Payline RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The vendor runs the service from two facilities with replication between them. The bank retains its own copy of the last two completed cycles' pay data, so a manual calculation of net pay is possible as a last resort. The bank's links to the vendor run through Tideline Network. Priority is placed on making the pay date: the emergency payment route uses the previous cycle's pay data with approved adjustments.

## Dependencies

Payline can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's recovery of its hosted environment under the service agreement
- Crewlist for input data (the *Crewlist System Overview* describes the feed)
- Current for deposit file processing (see the *Current Disaster Recovery and Resilience Plan*)
- Anchor for postings
- Tideline Network links to the vendor

## Recovery sequence

1. The incident manager declares the outage and HR Operations confirms the next pay date.
2. The vendor invokes recovery at its second facility.
3. Application Engineering confirms links and the latest Crewlist feed.
4. Payroll operations reruns validations, calculation and approval against the recovered data.
5. If recovery will pass the pay date, the emergency payment route is activated with Finance approval.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 29 August 2026
- **Scope:** a joint exercise with the vendor's second facility, with a full parallel calculation of a past cycle and a test deposit file to Current.
- **Result:** Payline recovered in 186 minutes, inside the objective (186 minutes against 191 minutes).
- **Observation:** The vendor's calculation met the objective. The extra time came from re-establishing the secure file link to Current at the new network address.

## Open gaps

1. The emergency payment route uses the prior cycle data and hasn't been agreed in writing with the CFO's office.
2. Regular tests of the vendor's recovery are annual; more frequent calendar-aligned testing is being sought.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027.
