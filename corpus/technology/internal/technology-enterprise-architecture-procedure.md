---
title: "Architecture Review Submission and Decision Procedure"
id: "technology-enterprise-architecture-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Enterprise Architecture"
version: "3.0"
effective: 2026-02-23
review: 2027-02-23
summary: "How a solution design is submitted to, reviewed by and decided by the Architecture Review Board."
systems: [api-gateway, esb, cloud-platform]
related: [arb-terms-of-reference, arb-minutes-2026-05, technology-enterprise-architecture-overview, sdlc-standard]
---

# Architecture Review Submission and Decision Procedure

## Purpose

To ensure that significant designs are reviewed consistently before build or purchase, and that decisions are recorded and traceable. It supports the Architecture Review Board's terms of reference.

## When it applies

A review is required for any new system or platform; a material change to a resilience tier 1 or tier 2 system involving new integration, data stores or hosting; any new third-party product; any workload moving to public cloud; and any request for an exception to an architecture standard.

## Roles

- **Solution owner:** submits and defends the design.
- **Domain architect:** sponsors the submission and pre-reviews it.
- **Security architect:** assesses threat model and controls.
- **ARB chair:** decides the agenda and the outcome.
- **Architecture Office:** records the decision.

## Steps

1. **Engage early.** The solution owner agrees scope with the domain architect and registers the initiative in the architecture repository.
2. **Prepare the submission.** Use the template: context, options considered, the logical and deployment design, data flows and classification, integration patterns, hosting region and failover design for tier 1 workloads, resilience tier, security threat model, cost and exit approach.
3. **Pre-review.** The domain architect and security architect review the draft and note gaps. The Architecture Office confirms completeness.
4. **Submit.** Submissions are lodged by the agenda cut-off set in the terms of reference. Late submissions need the chair's approval.
5. **Present.** The solution owner presents for about fifteen minutes; the ARB asks questions on conformance, risk and alternatives.
6. **Decide.** The ARB approves, approves with conditions, defers or rejects. Conditions have owners and dates.
7. **Record.** Within two working days the Architecture Office issues the decision and updates the repository, the exception register and the technology catalogue.
8. **Follow up.** Conditions are tracked. For tier 1 designs, Technology Resilience confirms that a recovery plan will be updated before go-live.

## Exceptions to standards

An exception is time-limited, has a risk statement and a plan to comply, and is approved by the ARB. Exceptions older than one year are listed in the quarterly report to the Technology and Cyber Risk Committee.

## Controls and records

Every decision has a unique reference, the submission pack and the minutes. The Architecture Office samples completed projects each quarter to check conditions were met.
