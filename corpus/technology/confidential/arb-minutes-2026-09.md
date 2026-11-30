---
title: "Architecture Review Board: Minutes, 2026-09"
id: "arb-minutes-2026-09"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Head of Enterprise Architecture"
version: "1.0"
effective: 2026-09-15
summary: "Minutes of the 15 September 2026 Architecture Review Board: exception ageing, API standard and second-region designs."
systems: [api-gateway, esb, cloud-platform, helm-iam]
related: [arb-terms-of-reference, technology-enterprise-architecture-procedure, cloud-migration-wave-3-status-report]
---

# Architecture Review Board: Minutes, 2026-09

## Attendees

Chair: Head of Enterprise Architecture. Members present: domain architects for Payments, Retail, Wealth, Capital Markets and Data; security architect; infrastructure architect; Head of Application Engineering (delegate). In attendance: representative of the Data and AI Governance Council. Secretary: Architecture Office.

## 1. Exception ageing

The Architecture Office reported that **19 exceptions older than two years** remained open, down from the January review. Seven expire in the next quarter and have no plan.

**Decision:** exceptions with no plan at expiry are closed and the system added to the technology debt register for the Technology and Cyber Risk Committee.

## 2. API design standard

The board approved version 3 of the API design standard for Causeway, introducing versioning rules for client-facing APIs and mandatory idempotency keys for payment-initiating calls.

## 3. Second-region designs

The infrastructure architect presented the failover design for tier 1 workloads once the second Skyward region is live. The board noted that the region is three weeks late.

**Decision:** approve the design. Tier 1 workloads may not be designated as live-live without a resilience test plan agreed with Technology Resilience.

## 4. Generative AI platform architecture

The Data architect presented the reference architecture for the Generative AI Platform: retrieval over approved document stores, an abstraction layer for models and an audit log of prompts. The board approved the architecture and asked that the audit log integrate with Lookout.

## Actions

| Action | Owner | Due |
|---|---|---|
| Plan or retire remaining exceptions | Heads of owning units | 2026-12-15 |
| Integrate prompt audit log with Lookout | Head of Data and Analytics (including AI) | 2026-11-30 |
