---
title: "Verity Disaster Recovery and Resilience Plan"
id: verity-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Digital Onboarding and Identity"
version: "1.3"
effective: 2026-04-13
review: 2027-04-13
summary: "Recovery objectives, vendor failover arrangements, manual fallback, last test result and open gaps for the Verity identity verification service."
systems: [verity]
policies: [bcm-standard, third-party-risk-policy]
related: [verity-system-overview, verity-runbook, onboard-recovery-plan, kyc-hub-recovery-plan, digital-identity-and-passkeys-charter]
---

# Verity Disaster Recovery and Resilience Plan

## Purpose and scope

Verity performs digital identity verification: document capture, biometric liveness and credit-bureau identity checks. It is delivered as software as a service by an external provider. This **confidential** plan describes the recovery objectives the bank requires of Verity, how the provider meets them, and what Juniper Bay does when the provider cannot. It is held under the *Business Continuity and Disaster Recovery Standard* and the *Third-Party Risk Management Policy*, and is reviewed with the third-party risk team as part of the provider's annual assessment.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Verity RTO (recovery time objective) | 239 minutes |
| Verity RPO (recovery point objective) | 17 minutes |

The RTO and RPO are contractual objectives with the provider. The RPO applies to verification session metadata; captured images and verification results are written to the Juniper Bay evidence store before a session completes, so evidence is not lost when the provider loses data.

## Recovery design

The provider runs Verity in two Canadian regions with data residency in Canada, as required by the contract. Failover is provider-managed; the bank is informed through the provider status feed and the support bridge. Juniper Bay's responsibilities are to detect the failure through Gangway and Gull health probes, declare a degraded mode and invoke the fallback.

The fallback is a manual verification procedure: clients are directed to a branch or the contact centre, or to the in-person video verification process run by Digital Onboarding and Identity, using dual-process identity methods acceptable under the *Know Your Client Standard*. Capacity for the manual path was sized for about 400 applications a day, far below normal digital volume, so the plan includes throttling Gangway rather than letting a queue form.

## Dependencies

- The provider's cloud hosting and its own credit-bureau connections
- Bureau Gateway for credit-bureau checks, which has separate availability
- Gangway and Gull as the calling channels, and Mariner KYC as the downstream record

## Recovery sequence

1. The Head of Digital Onboarding and Identity is paged when the Verity synthetic check fails for 10 minutes.
2. The provider's support bridge is opened and the estimated recovery time requested.
3. If the provider estimate exceeds the RTO, the incident manager declares a disaster.
4. Gangway is switched to the manual path banner; the throttle on new applications is set.
5. When the provider confirms recovery, a canary verification is run before throttling is lifted.

## Last recovery test

On 23 May 2026 the provider ran a regional failover exercise with Juniper Bay observing. Service was restored in 259 minutes, which missed the objective (259 minutes against 239 minutes). The provider attributed the delay to a certificate dependency. The provider has corrected the dependency and the bank's third-party assessment recorded the shortfall.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Re-test the failover with the corrected certificate process | Head of Digital Onboarding and Identity | 2026-12-04 |
| Extend manual capacity beyond 400 applications a day for a peak week | Head of Digital Onboarding and Identity | 2027-02-26 |
| Provider to provide an independent report on the corrected dependency | Head of Third-Party Risk Management | 2027-01-15 |
