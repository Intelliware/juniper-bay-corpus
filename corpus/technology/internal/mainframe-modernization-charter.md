---
title: "Mainframe Modernization: Programme Charter"
id: "mainframe-modernization-charter"
division: "technology"
classification: "internal"
doc_type: "programme-charter"
owner: "Chief Operating and Technology Officer"
version: "2.0"
effective: 2026-02-02
review: 2027-02-02
summary: "Charter for the Mainframe Modernization programme: objectives, scope, milestones, governance and risks."
systems: [mainframe, tidewater, keelson, mooring-servicing, tributary, esb, api-gateway, anchor]
refers_to: [mainframe-modernization-status-report]
related: [tidewater-system-overview, technology-strategy-fy2027, tech-risk-committee-terms-of-reference, keelson-system-overview]
---

# Mainframe Modernization: Programme Charter

## Problem

Several resilience tier 1 systems, including Tidewater (deposits), Keelson (consumer lending servicing) and Mooring Servicing (mortgage servicing), run on the Bedrock mainframe. Bedrock is dependable, but its cost per transaction, the scarcity of skills, the pace of change it permits and vendor licence terms make it a growing constraint. Digital channels, open banking and real-time payments now put read-heavy and always-on demands on a platform designed for batch.

## Objectives

1. Reduce the share of work processed on Bedrock by moving workloads that do not need to run there, starting with batch reporting extracts and read-only inquiry traffic.
2. Keep Tidewater, Keelson and Mooring Servicing as systems of record, without disruption to clients, while a long-term target for each is decided.
3. Lower mainframe run cost and vendor licence exposure over the five-year programme.
4. Build the skills and knowledge needed to operate the remaining mainframe estate safely.

## Scope

**In scope:** batch job inventory; offload of regulatory and management reporting extracts to Tributary; read-only inquiry services behind Causeway for contact-centre and digital views; assessment of Mooring Servicing and Keelson; options analysis for deposit core replacement; decommissioning of retired jobs and datasets; knowledge capture.

**Out of scope:** replacement of Tidewater before the options decision; changes to product rules owned by business divisions; the Anchor ledger platform.

## Milestones

| Milestone | Target |
|---|---|
| Batch inventory and classification | January 2026 |
| Reporting extracts offloaded | June 2026 |
| Read-only inquiry offload | March 2027 |
| Mooring Servicing assessment | September 2027 |
| Deposit core options decision | March 2028 |

Budget, spend and current RAG status are in the confidential *Mainframe Modernization: Steering Committee Status Report*.

## Governance

A steering committee chaired by the Chief Operating and Technology Officer, with the Group Head, Personal Banking, the Chief Financial Officer's delegate and the heads of Infrastructure and Cloud and Application Engineering, meets monthly. The Technology and Cyber Risk Committee releases funding by stage. The Architecture Review Board approves target designs.

## Dependencies

Tributary capacity and data quality rules; Slipway and Causeway for inquiry access; Anchor for reconciliation; Helm for access; Operations Centres for batch scheduling knowledge.

## Risks

Reconciliation differences between source and offload; loss of mainframe skills; vendor licence timing; competing demand for engineers from Cloud Migration Wave 3; and resilience risk during parallel running. Each has an owner in the programme risk register.
