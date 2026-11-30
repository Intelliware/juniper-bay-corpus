---
title: "Quay Operations Runbook"
id: "quay-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.2"
effective: 2025-12-14
review: 2026-12-15
summary: "How to run Quay: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["quay", "ballast", "gull", "mooring-idp", "market-data-hub"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["quay-recovery-plan"]
related: ["quay-system-overview", "ballast-system-overview", "gull-system-overview", "mooring-idp-system-overview", "incident-mgmt-standard"]
---

# Quay Operations Runbook

## Purpose and scope

Quay is the direct investing platform: web and mobile self-directed trading, order routing and market data display for Juniper Direct Investing clients.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Quay Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Quay System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Run the market-open readiness checks before 09:00.
2. Check order routing to Ballast and the exchanges.
3. Review Ticker market data latency.
4. Check login success through Mooring.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 07:00 | Market-open readiness checks |
| 09:30 | Market-open monitoring |
| 16:30 | Market close |
| 18:00 | Order and fill reconciliation with Ballast |
| Weekly | Release after market close |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Order routing errors | Error rate above threshold for 3 minutes | Page Direct Investing on-call |
| Market data stale | Quotes older than normal for 2 minutes | Engage the Ticker team |
| Login errors | Spike in sign-in failures | Engage Mooring operations |

## Common incidents

### Orders not reaching the exchange

**Symptom:** Orders stay in pending status

**Response:** Check routing, then Ballast; if routing is down, fail over per the plan and notify clients through Signal Flag.

### Prices stale

**Symptom:** Quotes freeze

**Response:** Restart the market data subscription and confirm with Ticker.

### Mobile app crash after release

**Symptom:** Crash reports spike

**Response:** Roll back the release through change management and notify Mobile Banking.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Quay on-call.
2. **Quay application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Releases on weekday evenings after market close; no changes in the first and last 30 minutes of a trading day. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Quay System Overview* needs the owner of the connected system as an approver.
