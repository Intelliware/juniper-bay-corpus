---
title: "Tideline Network Disaster Recovery and Resilience Plan"
id: network-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "4.2"
effective: 2026-04-11
review: 2027-04-11
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Tideline Network."
systems: [network, atm-fleet, teller-one]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [network-system-overview, network-runbook, atm-fleet-recovery-plan, teller-one-recovery-plan]
---

# Tideline Network Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Tideline Network is recovered after the loss of its production environment or of a data centre or region. The Tideline Network is built with redundant paths; the plan covers loss of an inter-data-centre route, loss of a core device pair, loss of the internet edge and loss of a data centre's network core. It is a **confidential** document. Recovery objectives and test results are held here so that the *Tideline Network System Overview* and *Tideline Network Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Tideline Network RTO (recovery time objective) | 25 minutes |
| Tideline Network RPO (recovery point objective) | 8 minutes |

The Tideline Network RTO runs from the moment the incident manager declares a disaster to the point at which data centres, branches and external partners can again reach each other over the surviving network paths. The Tideline Network RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Every critical element is paired: two core devices per site, two diverse inter-site routes, two internet providers and two carriers for branches. A single failure should cause no outage and the plan is aimed at double failures and site loss. The recovery point refers to device configuration: configurations are backed up to a repository outside the affected site at an interval, and restoring a device to a replacement uses the last backup.

## Dependencies

Tideline Network can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Carrier networks and their diverse routes
- Power and cooling at the data centres
- Configuration repository and backup system
- Helm for administrator access, or the break-glass route
- Lookout for flow visibility during recovery

## Recovery sequence

1. The incident manager declares the disaster and Infrastructure and Cloud identifies which paths remain.
2. Network operations shifts traffic to the surviving routes and confirms inter-site connectivity.
3. Dedicated segments to Payments Canada, the card networks and the secure zone are verified one by one.
4. Branch connectivity is checked and the sites on backup circuits are tracked.
5. Any failed device is replaced from the configuration repository.

The technology owner, the Head of Infrastructure and Cloud, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 26 September 2026
- **Scope:** a simulated loss of the primary data centre's network core, with traffic carried by the second data centre and the diverse routes.
- **Result:** Tideline Network recovered in 16 minutes, inside the objective (16 minutes against 25 minutes).
- **Observation:** Core connectivity was restored well inside the time allowed. The slower element was reconfirming the dedicated partner segments, each of which needed a partner-side check.

## Open gaps

1. Partner-side confirmation of dedicated segments relies on phone contact; partners have been asked to nominate on-call contacts.
2. The configuration backup interval leaves a window in which recent changes could be lost; the interval is being shortened.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027.
