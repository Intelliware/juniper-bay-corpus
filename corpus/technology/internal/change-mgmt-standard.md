---
title: "Technology Change Management Standard"
id: "change-mgmt-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Operating and Technology Officer"
version: "6.1"
effective: 2026-06-30
review: 2027-06-30
summary: "How technology changes are classified, approved, scheduled, implemented and reviewed."
systems: [service-desk, devops]
policies: [change-mgmt-standard, incident-mgmt-standard]
related: [cab-terms-of-reference, technology-it-service-management-procedure, technology-application-engineering-procedure, osfi-b13-compliance-mapping]
---

# Technology Change Management Standard

## Purpose and scope

This standard ensures production changes are planned, assessed, tested and reversible. It applies to all changes to production technology, including infrastructure, applications, configuration, data fixes and changes to vendor-hosted services that Juniper Bay controls.

## Roles

- **Change requester and change owner:** prepare the record, test evidence, implementation and rollback plans.
- **Independent reviewer:** checks technical content for higher-risk changes.
- **Change Advisory Board (CAB):** approves normal changes, sets freeze periods and reviews performance; see its *Terms of Reference*.
- **Head of IT Service Management:** owns this standard and the change process in Deckhand.

## Change types

| Type | Description | Approval |
|---|---|---|
| Standard | Pre-approved, low-risk, repeatable change with a template | Template approved once by CAB; peer review per change |
| Normal | Anything not standard | CAB, with independent technical review for tier 1 and tier 2 systems |
| Emergency | Needed to restore service or fix an exploited vulnerability | Emergency approver; retrospective review within five working days |

## Requirements

1. **Record first.** No production change without a Deckhand record linked to the system and its resilience tier.
2. **Risk and impact assessment.** Risk is rated using system tier, blast radius, novelty and reversibility.
3. **Test evidence.** Evidence of testing in a production-like environment is attached; Shipwright pipelines attach evidence automatically where enabled.
4. **Rollback.** Every change has a tested rollback or a stated reason it cannot be reversed.
5. **Separation of duties.** The person who writes a change cannot be its sole approver or implementer into production.
6. **Configuration changes.** Configuration-only changes are changes. Tier 1 configuration changes require independent review as specified in the CAB schedule of requirements, which also records the minimum lead times.
7. **Freeze periods.** The CAB sets freeze periods each year, published in the change calendar. Only emergency changes and approved exceptions proceed.
8. **Post-implementation review.** Failed and emergency changes are reviewed, and lessons feed incident and problem management.

## Exceptions and monitoring

Exceptions are approved by the Chief Operating and Technology Officer's delegate. The Change Management Office reports change failure rate, emergency change share and record quality to the Technology and Cyber Risk Committee. Reviewed annually.
