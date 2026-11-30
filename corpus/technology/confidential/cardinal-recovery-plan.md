---
title: "Cardinal Disaster Recovery and Resilience Plan"
id: "cardinal-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.3"
effective: 2026-08-19
review: 2027-08-20
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Cardinal."
systems: ["cardinal", "pilot", "switchyard", "beacon", "lighthouse", "anchor", "rewards-ledger"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["cardinal-system-overview", "cardinal-runbook", "pilot-recovery-plan", "switchyard-recovery-plan", "beacon-recovery-plan"]
---

# Cardinal Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Cardinal is recovered after the loss of its production environment or a data centre or region. Cardinal issues and manages the bank's credit cards: accounts, the authorizations interface, statements, rewards balances and chargeback and dispute handling. It is a vendor package hosted by the vendor. It is a **confidential** document. Recovery objectives and test results are held here so that the *Cardinal System Overview* and *Cardinal Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Cardinal RTO (recovery time objective) | 101 minutes |
| Cardinal RPO (recovery point objective) | 31 seconds |

The Cardinal RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Cardinal RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Cardinal is a vendor package hosted by the vendor in Canada. The vendor maintains the primary and secondary sites and tests failover with Juniper Bay once a year. Juniper Bay owns the integrations: the authorizations interface to Switchyard, the file feeds to Anchor and Rewards Ledger and the connectivity from the bank's network. During a vendor-side failover, Switchyard stands in on authorization with the issuer-processing limits agreed with Payments.

## Dependencies

Cardinal can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Vendor-hosted Cardinal sites and the vendor's replication
- Switchyard for authorizations and stand-in processing
- Tideline Network links to the vendor
- Pilot for limit reviews
- Anchor and Rewards Ledger feeds

## Recovery sequence

1. The incident manager confirms the vendor has declared a failover, or requests one under the service agreement.
2. The vendor brings the service up at its secondary site and confirms to Application Engineering.
3. Application Engineering re-establishes the file, message and network connections.
4. Business operations validate control totals and replay held items.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 13 June 2026
- **Scope:** the vendor's failover of Cardinal's account management services to its secondary Canadian site, with a joint test of the Switchyard authorization interface.
- **Result:** Cardinal recovered in 103 minutes, over the objective (103 minutes against 101 minutes).
- **Observation:** The failover exceeded the objective. The authorization interface re-established after the vendor's own database promotion finished, which took longer than the vendor's rehearsed time.

## Open gaps

1. The vendor's database promotion time exceeded its stated figure; Juniper Bay has raised this under the service agreement.
2. Dispute documents for the card networks are not covered in the exercise.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
