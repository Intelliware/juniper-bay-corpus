---
title: "Architecture Review Board: Minutes, 2026-05"
id: "arb-minutes-2026-05"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Head of Enterprise Architecture"
version: "1.0"
effective: 2026-05-12
summary: "Minutes of the 12 May 2026 Architecture Review Board: application retirement progress, region concentration rule and Wave 3 designs."
systems: [cloud-platform, quay, api-gateway, private-cloud]
related: [arb-terms-of-reference, cloud-migration-wave-3-charter, technology-enterprise-architecture-overview]
---

# Architecture Review Board: Minutes, 2026-05

## Attendees

Chair: Head of Enterprise Architecture. Members present: domain architects for Payments, Retail, Wealth, Capital Markets and Data; security architect; infrastructure architect; Head of Application Engineering (delegate). In attendance: Head of Technology Resilience (delegate). Secretary: Architecture Office.

## 1. Application retirement progress

The Architecture Office reported that **31 applications** had been retired year to date against the full-year plan, with the largest contributions from Wealth reporting tools and legacy branch forms.

**Decision:** retirement plans without a named decommission date will not be counted toward the target.

## 2. Region concentration rule

The chair briefed the board on the Technology and Cyber Risk Committee's decision to limit the share of tier 1 workloads in a single cloud region. Architects were asked to record the region of each tier 1 workload in the architecture repository.

**Decision:** tier 1 designs submitted from June must show the region distribution and the failover region.

## 3. Wave 3 target designs

The infrastructure architect presented target designs for the first digital-channel workloads. Quay's design raised a question about market-data latency to the second region.

**Decision:** approve all designs except Quay, which returns with measured latency figures from the proof of concept.

## 4. Data residency review

The board reviewed a proposal to place analytics workloads outside Canada. The Chief Privacy Officer's office advised that client personal information must remain in Canada unless specifically approved.

**Decision:** reject; analytics workloads using client personal information remain in Canadian regions.

## Actions

| Action | Owner | Due |
|---|---|---|
| Record region of every tier 1 workload | Architecture Office | 2026-06-30 |
| Quay latency evidence | Head of Application Engineering | 2026-06-16 |
