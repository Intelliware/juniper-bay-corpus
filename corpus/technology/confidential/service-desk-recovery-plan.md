---
title: "Deckhand Disaster Recovery and Resilience Plan"
id: service-desk-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of IT Service Management"
version: "2.2"
effective: 2026-04-05
review: 2027-04-05
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Deckhand."
systems: [service-desk, lookout, helm-iam, bcm-tool]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [service-desk-system-overview, service-desk-runbook, lookout-recovery-plan, helm-iam-recovery-plan, incident-mgmt-standard]
---

# Deckhand Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Deckhand is recovered after the loss of its production environment or of a data centre or region. Deckhand is a vendor-hosted SaaS service; the plan covers the vendor's recovery of the service and the bank's manual fallback for incident, change and request handling. It is a **confidential** document. Recovery objectives and test results are held here so that the *Deckhand System Overview* and *Deckhand Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Deckhand RTO (recovery time objective) | 152 minutes |
| Deckhand RPO (recovery point objective) | 1 hour 5 minutes |

The Deckhand RTO runs from the moment the incident manager declares a disaster to the point at which the bank can raise, update and approve tickets and changes on the restored service or on the interim fallback. The Deckhand RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The vendor operates the service from two Canadian facilities with replication between them. The bank holds its own daily export of tickets and configuration items in the data platform, so the essential records can be read if the service is down for a long time. The manual fallback is a shared incident log and an emergency-change email process, which the service desk rehearses each quarter.

## Dependencies

Deckhand can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's recovery of its hosted service under the service agreement
- Helm for sign-on to the replacement tool (see the *Helm Disaster Recovery and Resilience Plan*)
- The daily export held in Tributary
- Lifeboat for business service records
- Email and chat tools for the manual fallback

## Recovery sequence

1. The incident manager declares an outage of the service and the Head of IT Service Management activates the manual fallback.
2. The service desk opens the shared incident log and tells on-call teams the temporary channel.
3. IT Service Management raises a priority 1 case with the vendor and tracks recovery.
4. Emergency changes are approved by email with the Change Advisory Board chair.
5. Records created during the outage are entered into Deckhand after recovery.

The technology owner, the Head of IT Service Management, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 28 March 2026
- **Scope:** a table-top and live exercise of the manual fallback, plus the vendor's failover of the production instance to its second facility.
- **Result:** Deckhand recovered in 148 minutes, inside the objective (148 minutes against 152 minutes).
- **Observation:** The vendor's failover completed on time. The fallback ran well, but entering the interim records afterward took longer than the plan assumed.

## Open gaps

1. Records created during the fallback are keyed by hand afterward. A bulk import template is being built.
2. The daily export is not tested for restore into a replacement tool.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027 and will include a test restore of the export.
