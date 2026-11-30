---
title: "Openwater Disaster Recovery and Resilience Plan"
id: open-banking-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.2"
effective: 2026-05-04
review: 2027-05-04
summary: "Recovery objectives, failover design, consent data protection, last test result and open gaps for the Openwater consumer-driven banking platform."
systems: [open-banking]
policies: [bcm-standard, operational-resilience-framework]
related: [open-banking-system-overview, open-banking-runbook, api-gateway-recovery-plan, open-banking-launch-status-report, mooring-idp-recovery-plan]
---

# Openwater Disaster Recovery and Resilience Plan

## Purpose and scope

Openwater is the consumer-driven banking platform: consent management and data-sharing APIs for accredited third parties. This **confidential** plan covers the consent service, the consent ledger, the data-sharing API layer and the accredited-party registry cache. It is held under the *Business Continuity and Disaster Recovery Standard*.

The platform is a **resilience tier 2** system while the *Open Banking Launch* programme is in flight. The tier will be reviewed after the framework's obligations are confirmed.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Openwater RTO (recovery time objective) | 187 minutes |
| Openwater RPO (recovery point objective) | 7 minutes |

The consent ledger is the critical dataset: a lost or reversed consent revocation is a privacy event, not only an availability event. The ledger is therefore replicated synchronously and the 7-minute RPO applies to API usage logs and cached data only.

## Recovery design

Openwater runs in the primary Canadian region of the public cloud provider with a standby in the second region. The consent ledger uses synchronous replication; API services are redeployed from the pipeline on declaration. Calls arrive through Causeway, so a Causeway failure is also an Openwater failure and the Causeway recovery plan takes precedence.

On recovery, the platform replays revocations before any data sharing resumes. No data is released to a third party until the revocation replay completes.

## Dependencies

- Causeway for external and internal API traffic
- Mooring for client authentication in the consent journey
- Tidewater, through Slipway, for the data shared
- The accredited-party registry, whose cached copy remains valid for a limited period if the registry is unavailable

## Recovery sequence

1. The incident manager declares the disaster.
2. Data sharing is suspended at Causeway so that no stale consent state is used.
3. The standby is promoted and the redeployment completed.
4. Revocations are replayed and the consent ledger is reconciled against the last audit export.
5. Open Banking runs the synthetic consent and data request, then lifts the suspension.

## Last recovery test

On 10 October 2026 the team completed a standby promotion exercise. Recovery took 203 minutes, which missed the objective (203 minutes against 187 minutes). The revocation replay took far longer than planned because the replay job had not been load tested with launch-scale volumes.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Parallelize and load test the revocation replay | Head of Open Banking (consumer-driven banking) | 2026-12-18 |
| Re-test at launch-scale consent volumes | Head of Open Banking (consumer-driven banking) | 2027-02-12 |
| Confirm the resilience tier at launch | Chief Digital Officer | 2026-12-10 |
