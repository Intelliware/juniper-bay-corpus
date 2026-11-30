---
title: "Anchor Disaster Recovery and Resilience Plan"
id: anchor-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-07-27
review: 2027-07-27
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Anchor."
systems: [anchor, tidewater, keelson, cardinal, current, ballast, ledgerline, procure]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [anchor-system-overview, anchor-runbook, tidewater-recovery-plan, keelson-recovery-plan, cardinal-recovery-plan]
---

# Anchor Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Anchor is recovered after the loss of its production environment or of a data centre or region. Anchor runs on the Drydock private cloud; the plan covers the posting interfaces, the ledger engine and database and the reconciliation and reporting layers. It is a **confidential** document. Recovery objectives and test results are held here so that the *Anchor System Overview* and *Anchor Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Anchor RTO (recovery time objective) | 115 minutes |
| Anchor RPO (recovery point objective) | 58 seconds |

The Anchor RTO runs from the moment the incident manager declares a disaster to the point at which source systems can post to the ledger again and the ledger is consistent with source control totals. The Anchor RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The ledger database replicates synchronously between the two data centres and the application tiers are installed at both. Source systems queue postings while Anchor is unavailable, and the posting interface is idempotent so that queued items can be replayed without duplicating postings. Recovery is therefore to restore the database and application at the surviving site, then reconcile against source control totals before releasing the queued postings.

## Dependencies

Anchor can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Source systems that queue postings, especially Tidewater (see the *Tidewater Disaster Recovery and Resilience Plan*)
- Slipway for event postings
- Ledgerline for financial close (see the *Ledgerline Disaster Recovery and Resilience Plan*)
- Helm for privileged access

## Recovery sequence

1. The incident manager declares the disaster and Finance Operations confirms whether a close is in progress.
2. Infrastructure and Cloud promotes the database replica at the surviving site.
3. Application Engineering starts the ledger and posting interface tiers.
4. Source system owners are asked to release queued postings in a set order.
5. Reconciliation to source control totals is run and signed off by Finance Operations.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 2 May 2026
- **Scope:** a switch of Anchor to the second data centre during a simulated month-end window, with queued postings replayed from three source systems.
- **Result:** Anchor recovered in 120 minutes, over the objective (120 minutes against 115 minutes).
- **Observation:** The restored ledger took longer than planned because the reconciliation step was run after the queued postings had been released, which required a re-run.

## Open gaps

1. The release order and the reconciliation step are not enforced by the tooling; a gating check is planned.
2. Month-end close under failover is exercised in a simulation, not with a live close.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027, timed to a live close.
