---
title: "Slipway System Overview"
id: esb-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Enterprise Architecture"
version: "2.0"
effective: 2026-03-10
review: 2027-03-10
summary: "What Slipway does, how it connects the bank's core systems with events and messages and what depends on it."
systems: [esb, tidewater, current, api-gateway, tributary]
products: [online-banking, mobile-app]
policies: [bcm-standard, change-mgmt-standard, data-classification, data-governance-policy]
refers_to: [esb-recovery-plan]
related: [esb-runbook, esb-recovery-plan, tidewater-system-overview, current-system-overview, api-gateway-system-overview]
---

# Slipway System Overview

## Purpose

Slipway is the enterprise service bus and event streaming backbone. It carries synchronous messages and asynchronous events between core systems: for example, balance-change events from Tidewater, payment status events from Current and the feeds that fill the data platform. If it is unavailable, systems can't exchange events, channel calls to the core slow or fail and the data platform stops receiving updates. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Head of Enterprise Architecture | Integration patterns and standards; the Architecture Review Board reviews new integrations |
| Head of Application Engineering | Operates the integrations and queues for the core systems |
| Head of Enterprise Architecture | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Application teams** who publish and consume events.
- **Integration support** who manage queues and routes.
- **Enterprise Architecture** who govern the catalogue of interfaces.

## Architecture and hosting

Slipway is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Slipway is a vendor package on the Drydock private cloud. A messaging tier provides queues and request-reply routing with transformation from modern formats into mainframe transactions; an event streaming tier provides ordered, replayable topics; and a management tier publishes the catalogue of interfaces. Channels reach the core through the Causeway API gateway, which sits in front of Slipway.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | Both | Balance-change events out; mainframe transaction requests in and responses |
| Current | Both | Payment status events and instructions |
| Causeway | Both | API calls from Causeway translated into backend requests |
| Tributary | Out | Event streams and change feeds for the data platform |

## Data

Slipway handles message payloads in transit and short-term retained events on topics. The payloads include personal and financial data classified **Confidential – Client**; retention on topics is limited and archived data lands in Tributary under the *Data Governance Policy*.

## Support and change

Enterprise Architecture owns the platform standards; Application Engineering operates the routes for the core; the vendor provides third line support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Slipway Operations Runbook*.

## Resilience

Many systems depend on Slipway, so its recovery is early in the sequence for most other tier 1 recovery plans. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Slipway Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
