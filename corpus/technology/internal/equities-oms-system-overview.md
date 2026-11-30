---
title: "Spinnaker System Overview"
id: equities-oms-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-05-18
review: 2027-05-18
summary: "What Spinnaker, the equities order and execution management system, does, how it is built and what it connects to."
systems: [equities-oms, market-data-hub, clearpoint, meridian-risk, controlroom, private-cloud]
policies: [bcm-standard, change-mgmt-standard, trading-limits-policy, information-barriers]
refers_to: [equities-oms-recovery-plan]
related: [equities-oms-runbook, market-data-hub-system-overview, clearpoint-system-overview, controlroom-system-overview, meridian-risk-system-overview]
---

# Spinnaker System Overview

## Purpose

Spinnaker is the order and execution management system for Global Markets – Equities and for the institutional equities business of Juniper Bay Securities Inc. and Juniper Bay Securities USA LLC. Traders and sales traders use it to capture client and house orders, work them manually or through algorithms, route them to exchanges and alternative trading systems with a smart order router, and allocate fills to accounts. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Global Markets – Equities | Order handling rules, algorithms and routing policy |
| Head of Capital Markets Middle Office | Allocations, breaks and trade corrections |
| Head of Application Engineering | Technology owner |
| Chief Compliance Officer | Owns the monitoring controls that rely on Spinnaker data |

## Architecture and hosting

Spinnaker is a licensed vendor package hosted on **Drydock** in the primary data centres. Its parts are an order management core, a FIX gateway with one session per venue or client, a smart order router, an algorithm container and a database with a full order audit trail. Real-time quotes and depth come from **Ticker**. The audit trail is designed so that every order event is time-stamped and can be reconstructed for supervision.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ticker | In | Quotes, depth and reference data |
| Clearpoint | Out | Executions and allocations for confirmation and settlement |
| Meridian | Out | Positions and exposure for intraday risk |
| Watchkeeper | Both | Restricted-list checks in; order and execution feed out for surveillance |
| Helm | In | Authentication and entitlements |
| Venues and clients | Both | FIX order flow |

## Data

Order, execution and client identifiers are **Confidential – Client** and are subject to the information barriers set in the *Information Barriers and Control Room Policy*. Order data is retained under the *Records Management and Retention Policy*.

## Support and change

Releases follow vendor certification cycles for venue changes and the *Technology Change Management Standard* for Juniper Bay changes. Venue-driven releases cannot slip, so they take priority in the Change Advisory Board's weekly agenda. Day-to-day operation is in the *Spinnaker Operations Runbook*.

## Resilience

Spinnaker's database is replicated to the secondary data centre. Recovery objectives, the handling of working orders and the latest exercise are described in the confidential *Spinnaker Disaster Recovery and Resilience Plan*.
