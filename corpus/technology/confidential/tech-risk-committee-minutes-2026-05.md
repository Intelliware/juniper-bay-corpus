---
title: "Technology and Cyber Risk Committee: Minutes, 2026-05"
id: "tech-risk-committee-minutes-2026-05"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-05-21
summary: "Minutes of the May 2026 Technology and Cyber Risk Committee: cloud region concentration limit, availability shortfall and AI risk."
systems: [cloud-platform, api-gateway, esb, estuary]
related: [tech-risk-committee-terms-of-reference, technology-quarterly-review-fy2026-q2, cloud-migration-wave-3-status-report]
---

# Technology and Cyber Risk Committee: Minutes, 2026-05

## Attendees

Chair: Chief Operating and Technology Officer. Members present: Chief Information Security Officer; Chief Data and Analytics Officer; Head of Infrastructure and Cloud; Head of Application Engineering; Head of IT Service Management; Head of Technology Resilience; Head of Enterprise Architecture. In attendance: Head of Operational Risk; Head of Third-Party Risk Management. Secretary: Technology Risk and Governance Office.

## 1. Cloud region concentration

With Wave 3 mobilising, the committee reviewed the third-party risk assessment of the public cloud provider's primary region. The Head of Third-Party Risk Management noted the expectations in OSFI Guideline B-10 on concentration and exit.

**Decision:** no single cloud region may host more than **41 percent of tier 1 workloads** measured by count of tier 1 systems. The Head of Infrastructure and Cloud will report the position quarterly and the Architecture Review Board will check each tier 1 design against the limit. Wave 3 sequencing is to be revised accordingly.

## 2. Availability shortfall and the two integration incidents

The Head of IT Service Management presented the Causeway and Slipway incident reviews. The committee questioned whether peer review was adequate for configuration-only changes.

**Decision:** the Change Advisory Board is asked to require independent review of tier 1 configuration changes. The Head of Application Engineering will add synthetic transaction checks.

## 3. Generative AI risk

The Chief Data and Analytics Officer presented the pilot's risk assessment. The committee asked that logging of prompts and outputs be confirmed as retained for the period set in the *Records Management and Retention Policy*.

## 4. Recovery test re-tests

The Head of Technology Resilience confirmed that the two failed tests from the first quarter passed on re-test.

## Actions

| Action | Owner | Due |
|---|---|---|
| Quarterly region concentration report | Head of Infrastructure and Cloud | 2026-08-31 |
| Independent review rule for tier 1 configuration changes | Head of IT Service Management | 2026-06-30 |
| Confirm prompt log retention | Chief Data and Analytics Officer | 2026-06-18 |
