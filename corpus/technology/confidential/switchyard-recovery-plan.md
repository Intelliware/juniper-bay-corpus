---
title: "Switchyard Disaster Recovery and Resilience Plan"
id: switchyard-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-05-26
review: 2027-05-26
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Switchyard."
systems: [switchyard, cardinal, atm-fleet, tidewater, beacon, acquirer-host]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [switchyard-system-overview, switchyard-runbook, cardinal-recovery-plan, atm-fleet-recovery-plan, tidewater-recovery-plan]
---

# Switchyard Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Switchyard is recovered after the loss of its production environment or of a data centre or region. Switchyard is an active pair across both primary data centres; the plan covers the loss of one site, a network link failure and loss of the issuing back-ends. It is a **confidential** document. Recovery objectives and test results are held here so that the *Switchyard System Overview* and *Switchyard Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Switchyard RTO (recovery time objective) | 80 minutes |
| Switchyard RPO (recovery point objective) | 8 seconds |

The Switchyard RTO runs from the moment the incident manager declares a disaster to the point at which card networks are routing all authorizations to the surviving site and approvals are flowing normally. The Switchyard RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Both data centres process authorizations at once and each is sized for the full peak. The transaction log and the rules database replicate synchronously within the pair. Card networks hold links to both sites, so loss of a site is a rerouting performed by the network rather than a failover. The recovery action is therefore to confirm the surviving site's capacity, re-establish any link lost with the site and re-synchronize the rules database when the failed site returns. Stand-in limits apply for any issuer back-end that is still recovering.

## Dependencies

Switchyard can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Hardware security modules at both sites
- Card network links through Tideline Network (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Cardinal, Tidewater and Beacon, whose own recovery sets the point at which stand-in ends
- Slipway routes for authorization events
- Helm for privileged recovery access

## Recovery sequence

1. The incident manager declares the disaster and the Head of Card Issuing Processing confirms stand-in limits.
2. Payments Operations asks each card network to confirm routing to the surviving site.
3. Infrastructure and Cloud verifies the surviving site's capacity and network paths.
4. Application Engineering re-establishes any lost link and checks approval rates.
5. Authorization holds made during stand-in are reconciled with Cardinal and Tidewater once recovered.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 22 August 2026
- **Scope:** a planned loss of the primary site in a quiet period, with the card networks routing all traffic to the second site.
- **Result:** Switchyard recovered in 85 minutes, over the objective (85 minutes against 80 minutes).
- **Observation:** Approvals continued throughout. The test ran slightly over because two network links needed manual re-registration at the surviving site.

## Open gaps

1. Two card network link registrations are manual and take longer than the plan assumes; the networks have been asked to pre-register both sites.
2. Stand-in exposure is reconciled by hand after recovery; automating it is in the FY2027 plan.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will start from pre-registered links.
