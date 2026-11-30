---
title: "Production Release Readiness Procedure"
id: "technology-application-engineering-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-07-13
review: 2027-07-13
summary: "The checks an Application Engineering team must complete before a release is promoted to production."
systems: [devops, service-desk]
policies: [sdlc-standard, change-mgmt-standard]
related: [change-mgmt-standard, sdlc-standard, technology-incident-review-06, cab-terms-of-reference]
---

# Production Release Readiness Procedure

## Purpose

To ensure that every production release is tested, secure, supportable and recoverable, with evidence attached to the change record. It applies the *Technology Change Management Standard* and the *Secure Software Development Standard* to release work.

## Scope

All releases of applications, configuration and data changes for systems owned by Application Engineering, including releases of vendor packages and configuration-only changes.

## Roles

- **Release owner:** accountable for readiness.
- **Quality engineer:** certifies test results.
- **Application Security:** confirms scan results.
- **Operations Centres or on-call support:** accepts the release into operation.
- **Independent reviewer:** reviews tier 1 configuration changes.
- **Change manager:** submits for CAB where required.

## Readiness checklist

1. **Scope and change record.** A Deckhand change record exists, linked to the system and resilience tier, with the release contents listed.
2. **Testing evidence.** Functional, regression and performance results from a production-like environment; for batch changes, a combined-load test with existing batch jobs; for scaling-related changes, capacity limits checked.
3. **Security evidence.** Static analysis, dependency, secret and image scans clear, with no open critical findings, or approved exceptions.
4. **Configuration check.** Environment-specific settings, limits and thresholds are reviewed to ensure that nothing from a proof of concept or a lower environment is carried forward, and units of measurement are confirmed.
5. **Rollback.** A tested rollback plan with the decision criteria and the person who can invoke it.
6. **Monitoring.** Dashboards, alerts and synthetic checks cover the release; alert thresholds match the service's volume.
7. **Data.** Migration scripts tested; data impact and downstream consumers notified.
8. **Operational acceptance.** Support runbook updated and the on-call team briefed. Recovery plan updated if the architecture changed.
9. **Communication.** Business owner and service desk informed of timing and possible effects.

## Steps

1. The release owner completes the checklist in the pipeline, which blocks promotion if mandatory evidence is missing.
2. The change manager submits normal changes to the CAB; standard changes use approved templates.
3. After approval, the release is deployed in the agreed window in phases where possible, with a monitoring period before the next phase.
4. The release owner confirms success or invokes rollback, and closes the change with a post-implementation note.

## Controls and records

Pipeline logs, checklists and approvals are retained with the change record. Failed releases are reviewed within five working days.
