---
title: "Zero Trust Security: Programme Charter"
id: "zero-trust-security-charter"
division: "technology"
classification: "internal"
doc_type: "programme-charter"
owner: "Chief Operating and Technology Officer"
version: "1.2"
effective: 2026-01-26
review: 2027-01-26
summary: "Charter for the Zero Trust Security programme: objectives, scope, milestones, governance and risks."
systems: [helm-iam, mooring-idp, lookout, network, esb]
refers_to: [zero-trust-security-status-report]
related: [access-control-standard, technology-cyber-security-overview, info-security-policy, zero-trust-security-status-report]
---

# Zero Trust Security: Programme Charter

## Problem

Juniper Bay's security model historically relied on strong perimeters around the data centres and the branch network. Remote work, cloud workloads, third-party access and phishing-driven credential theft have eroded that assumption. A zero trust approach treats every request as untrusted until the user, the device and the context are verified.

## Objectives

1. Verify identity strongly, with phishing-resistant authentication for privileged and remote access.
2. Verify device health before allowing access to applications.
3. Limit lateral movement through micro-segmentation of critical network zones, starting with payments.
4. Authenticate service-to-service traffic on Slipway and Causeway.
5. Retire the legacy remote access VPN.

## Scope

**Phase 1 (complete):** device posture checks, conditional access through Helm, privileged access controls.

**Phase 2:** micro-segmentation of the payments zone, mutual authentication for service traffic, extension of posture checks to contractors, retirement of the VPN.

**Out of scope:** client authentication (owned by the Mooring identity platform) and fraud controls (owned by Payments).

## Milestones

| Milestone | Target |
|---|---|
| Device posture and conditional access (phase 1) | July 2026 |
| Payments zone design | December 2026 |
| Service authentication on Slipway | June 2027 |
| VPN retirement | October 2027 |

Budget, spend and status are in the confidential *Zero Trust Security: Steering Committee Status Report*.

## Governance

A steering committee chaired by the Chief Information Security Officer reports to the Chief Operating and Technology Officer. The Technology and Cyber Risk Committee releases funding by stage. The Architecture Review Board approves segmentation designs.

## Dependencies

Helm capability; Lookout for telemetry; Tideline Network changes governed by the Change Advisory Board; Teller One and branch device refresh; service desk readiness for increased support demand.

## Risks

Legacy applications that cannot present modern authentication; user friction and support load; incomplete asset inventory; changes to network segmentation that cause outages. Phishing and DNS incidents of FY2026 are inputs to the design.
