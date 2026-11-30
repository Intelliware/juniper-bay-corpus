---
title: "Signal Flag Disaster Recovery and Resilience Plan"
id: notify-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Mobile Banking"
version: "1.6"
effective: 2026-03-02
review: 2027-03-02
summary: "Recovery objectives, failover design, queue handling, last test result and open gaps for the Signal Flag client notifications platform."
systems: [notify]
policies: [bcm-standard, operational-resilience-framework]
related: [notify-system-overview, notify-runbook, gull-recovery-plan, beacon-recovery-plan, cardinal-recovery-plan]
---

# Signal Flag Disaster Recovery and Resilience Plan

## Purpose and scope

Signal Flag sends client notifications: push, SMS and email alerts for transactions, fraud and statements. This **confidential** plan covers the message queues, the template service, the channel adapters for push, SMS and email, and the preference store. It is held under the *Business Continuity and Disaster Recovery Standard*. Signal Flag is a **resilience tier 2** system, but fraud alerts raised by Beacon are treated as a priority class with their own recovery handling.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Signal Flag RTO (recovery time objective) | 164 minutes |
| Signal Flag RPO (recovery point objective) | 26 seconds |
| Fraud alert path RTO | Included in the above, with manual fraud-team calling as the fallback while it is down |

The RPO is the maximum number of queued but undelivered messages that may be lost or need to be regenerated.

## Recovery design

The queues and adapters run in the public cloud in two Canadian regions, with the primary region active and the second region receiving replicated queue state. If the primary fails, the second region is promoted and queue replay begins. Messages carry idempotency keys so that replay does not send duplicates to clients. The channel adapters connect to push, SMS and email carriers that are external service providers; carrier outages are handled separately in the *Signal Flag Operations Runbook*.

During recovery, Beacon fraud alerts have priority over statement and marketing notifications, and marketing messages are held until the platform has been stable for 60 minutes.

## Dependencies

- Skyward and the public cloud queueing services
- Beacon and Cardinal for fraud and card event streams, Tidewater for transaction events
- External carriers and the app stores' push services
- Gull for in-app message inbox

## Recovery sequence

1. The incident manager declares the disaster.
2. The second region is promoted; the queue replication position is recorded.
3. Fraud alert templates are validated first, then transaction alerts, then statements.
4. Mobile Banking reviews replay counts against duplicates.
5. The Fraud Operations team confirms alerts are arriving and stops manual calling.

## Last recovery test

On 26 September 2026 the team promoted the second region. Recovery took 158 minutes, inside the objective (158 minutes against 164 minutes). The replay produced 112 duplicate push messages out of the test volume, traced to a missing idempotency key on one template family.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Add idempotency keys to all templates | Head of Mobile Banking | 2026-12-11 |
| Agree a carrier failover for SMS with the provider | Head of Mobile Banking | 2027-01-29 |
