---
title: "Teller One Disaster Recovery and Resilience Plan"
id: "teller-one-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-03-03
review: 2027-03-04
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Teller One."
systems: ["teller-one", "tidewater", "lighthouse", "vaultline", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["teller-one-system-overview", "teller-one-runbook", "tidewater-recovery-plan", "lighthouse-recovery-plan", "vaultline-recovery-plan"]
---

# Teller One Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Teller One is recovered after the loss of its production environment or a data centre or region. Teller One is the branch platform for cash transactions, account opening and service requests. It is the screen tellers and platform representatives use for most daily branch work. It is a **confidential** document. Recovery objectives and test results are held here so that the *Teller One System Overview* and *Teller One Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Teller One RTO (recovery time objective) | 89 minutes |
| Teller One RPO (recovery point objective) | 47 seconds |

The Teller One RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Teller One RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Teller One runs on Drydock in an active and standby pattern across the two primary data centres, with the database replicated continuously. If the platform is unavailable, branches switch to the offline stand-in procedure, which uses locally cached account data and defined transaction limits. Branch network connectivity relies on the Tideline Network.

## Dependencies

Teller One can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Tideline Network branch WAN
- Tidewater for posting
- Vaultline for cash
- Lighthouse and Anchor integrations

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Teller One database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 25 April 2026
- **Scope:** failover of the Teller One application and database to the second primary data centre, with a sample of 12 branches running in contingency mode.
- **Result:** Teller One recovered in 93 minutes, over the objective (93 minutes against 89 minutes).
- **Observation:** The recovery exceeded the objective by a few minutes. Branches resumed using the stand-in procedure, which limits cash transactions to defined amounts, until the full service returned.

## Open gaps

1. Branch WAN failover and Teller One failover are tested separately.
2. The offline stand-in limits are reviewed annually; some branches hold older cached data.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
