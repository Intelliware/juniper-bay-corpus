---
title: "Technology and Operations Quarterly Business Review – FY2026 Q2"
id: "technology-quarterly-review-fy2026-q2"
division: "technology"
classification: "confidential:technology"
doc_type: "quarterly-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-05-26
summary: "Technology and Operations performance for fiscal Q2 2026 (February to April 2026)."
systems: [mainframe, cloud-platform, lookout, service-desk, api-gateway]
related: [technology-quarterly-review-fy2026-q1, technology-quarterly-review-fy2026-q3, tech-risk-committee-minutes-2026-05]
---

# Technology and Operations Quarterly Business Review – FY2026 Q2

## Headlines

Q2 was a difficult quarter for service. Tier 1 channel availability was **99.948 percent**, below the target, because of two severity 1 incidents on shared integration platforms. Expense was **CAD 702 million** against plan of CAD 698 million, an overspend explained by incident response and the early start of Wave 3 design.

## Scorecard

| Measure | Result | Status |
|---|---|---|
| Tier 1 channel availability | 99.948 percent | Red |
| Severity 1 incidents | 6 | Red |
| Critical vulnerabilities past remediation date | 5 | Green |
| Change failure rate | 3.6 percent | Red |
| Recovery tests passed within objective | 9 of 11 | Amber |

## Why availability slipped

Both significant incidents involved configuration changes to shared services: the Causeway API gateway rate-limit change and the Slipway queue configuration. The post-incident reviews for each are filed with Technology and Operations. The Change Advisory Board tightened pre-implementation peer review for configuration-only changes on tier 1 integration platforms from May.

## Delivery

- Wave 2 completed; Wave 3 mobilised with a charter approved by the Technology and Cyber Risk Committee.
- Generative AI Platform pilot reached its first three approved use cases, all internal-facing.
- Operations Centres moved two payments exception queues onto the new work-management tool.

## Third-party and resilience notes

The public cloud provider notified the bank of a regional service degradation in March that affected two non-client-facing workloads on Skyward; no client impact resulted, and the event was used as a live test of the escalation path under the *Cloud Security and Adoption Standard*. Eleven recovery tests were run; the two that missed their objectives involve a mainframe-hosted and a private-cloud system, and both have remediation owners named in their recovery plans.

## Actions

1. Head of Application Engineering to add synthetic transaction monitoring for gateway rate limits.
2. Chief Operating and Technology Officer to brief the Risk Committee of the Board on the availability shortfall.
3. Head of Technology Resilience to report re-test results at the May Technology and Cyber Risk Committee.
