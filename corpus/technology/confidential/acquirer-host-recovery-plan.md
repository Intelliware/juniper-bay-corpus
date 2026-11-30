---
title: "Wharf Disaster Recovery and Resilience Plan"
id: acquirer-host-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-03-31
review: 2027-03-31
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Wharf."
systems: [acquirer-host, switchyard, anchor, beacon]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [acquirer-host-system-overview, acquirer-host-runbook, switchyard-recovery-plan, anchor-recovery-plan, beacon-recovery-plan]
---

# Wharf Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Wharf is recovered after the loss of its production environment or of a data centre or region. Wharf is hosted by the vendor, so the plan covers both the vendor's recovery of the platform and the bank's recovery of its links, configuration and settlement controls. It is a **confidential** document. Recovery objectives and test results are held here so that the *Wharf System Overview* and *Wharf Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Wharf RTO (recovery time objective) | 100 minutes |
| Wharf RPO (recovery point objective) | 34 seconds |

The Wharf RTO runs from the moment the incident manager declares a disaster to the point at which merchant authorizations are being processed at the vendor's recovery site and the bank's links to it are carrying traffic. The Wharf RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The vendor runs the platform in two facilities and commits to recover to the secondary under the service agreement. The bank keeps its own configuration repository, so merchant pricing and settlement instructions can be re-applied if the vendor environment is rebuilt. The bank's dedicated links terminate in both primary data centres and are provisioned to the vendor's secondary facility so the bank can follow the vendor's failover without a network change. The bank leads the business side: it communicates with merchants, controls settlement and reconciles the interim period.

## Dependencies

Wharf can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's recovery of its hosted environment under the service agreement
- Dedicated links to the vendor's secondary facility (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Switchyard for authorizations (see the *Switchyard Disaster Recovery and Resilience Plan*)
- Anchor for settlement posting
- Merchant Services communications for merchant notifications

## Recovery sequence

1. The incident manager is told by the vendor or by alerting that the hosted environment is lost and declares an incident.
2. The bank asks the vendor to invoke its recovery and receives the committed timeline.
3. Infrastructure and Cloud confirms the links to the secondary facility.
4. Merchant Services notifies merchants and Payments Operations holds settlement until the vendor confirms balances.
5. Application Engineering reconciles the interim transactions and releases settlement.

The technology owner, the Head of Application Engineering, leads the recovery. The bank cannot fix the vendor's platform, so the Head of Application Engineering also tracks the vendor's progress against the service agreement and reports shortfalls to the vendor risk team.

## Last recovery test

- **Date:** 4 April 2026
- **Scope:** a joint exercise with the vendor to move the production merchant configuration to the vendor's secondary facility with a sample of test merchants and terminals.
- **Result:** Wharf recovered in 98 minutes, inside the objective (98 minutes against 100 minutes).
- **Observation:** The vendor's switch worked, and the bank's links were ready. The elapsed time included a delay while the vendor's operations desk obtained approval internally.

## Open gaps

1. The vendor's internal approval step is not under the bank's control; a pre-authorized declaration process is being negotiated.
2. The bank has not independently recreated its merchant configuration from the repository.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next joint exercise is scheduled for the second half of FY2027 and will include a configuration rebuild.
