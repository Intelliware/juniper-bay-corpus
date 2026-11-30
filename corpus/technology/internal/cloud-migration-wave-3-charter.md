---
title: "Cloud Migration Wave 3: Programme Charter"
id: "cloud-migration-wave-3-charter"
division: "technology"
classification: "internal"
doc_type: "programme-charter"
owner: "Chief Operating and Technology Officer"
version: "1.1"
effective: 2026-03-02
review: 2027-03-02
summary: "Charter for Cloud Migration Wave 3: objectives, scope, milestones, governance and risks."
systems: [cloud-platform, private-cloud, network, api-gateway, quay, lookout]
policies: [cloud-standard]
refers_to: [cloud-migration-wave-3-status-report]
related: [cloud-standard, technology-strategy-fy2027, arb-terms-of-reference, technology-infrastructure-and-cloud-overview]
---

# Cloud Migration Wave 3: Programme Charter

## Problem

Waves 1 and 2 moved digital channel services and several data workloads to Skyward. Remaining eligible workloads still run in Drydock or in the data centres at higher cost and slower change cadence. Wave 3 extends cloud use to more complex workloads, including resilience tier 1 systems, and requires a second region to meet concentration expectations.

## Objectives

1. Move the approved list of workloads to Skyward by the end of FY2027, or record an approved exception.
2. Stand up a second Skyward region with a tested failover design, so no single region holds a disproportionate share of tier 1 workloads.
3. Retire the Drydock capacity freed up and reduce data-centre footprint.
4. Meet the *Cloud Security and Adoption Standard*, including data residency, exit plans and provider oversight.

## Scope

**In scope:** landing zone and network for the second region; migration of digital, data and selected trading-adjacent workloads, including the Quay direct investing platform; integration with Lookout and Helm; decommissioning of source environments; cost tracking.

**Out of scope:** the mainframe estate (covered by Mainframe Modernization); software-as-a-service adoption decisions; applications flagged for retirement.

## Approach

Workloads are grouped into blocks and sequenced by risk. Each is assessed for fit, rehosted, refactored or retired. Designs go to the Architecture Review Board, including the region distribution and failover design for tier 1 workloads. Cut-over uses a production readiness checklist covering capacity limits, monitoring, recovery testing and rollback.

## Milestones

| Milestone | Target |
|---|---|
| Landing zone, primary region | January 2026 |
| First six workloads live | August 2026 |
| Second region landing zone | Autumn 2026 |
| Next block of workloads | March 2027 |
| Final block | August 2027 |

Budget, spend and RAG status are in the confidential *Cloud Migration Wave 3: Steering Committee Status Report*.

## Governance

Steering committee chaired by the Chief Operating and Technology Officer, meeting monthly; funding released by stage through the Technology and Cyber Risk Committee.

## Dependencies and risks

Network landing zone delivery; security tooling integration; vendor licence terms; egress costs; competing demand for engineers; skill gaps in cloud operations; concentration and exit risk with the public cloud provider. A lesson from incident reviews is that proof-of-concept settings must not carry into production.
