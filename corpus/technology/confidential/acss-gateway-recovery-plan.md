---
title: "ACSS Gateway Disaster Recovery and Resilience Plan"
id: acss-gateway-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-08-30
review: 2027-08-30
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for ACSS Gateway."
systems: [acss-gateway, current, tidewater, image-clearing]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [acss-gateway-system-overview, acss-gateway-runbook, current-recovery-plan, tidewater-recovery-plan, image-clearing-recovery-plan]
---

# ACSS Gateway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how ACSS Gateway is recovered after the loss of its production environment or of a data centre or region. ACSS Gateway has servers in both primary data centres; the plan covers loss of a data centre and loss of the file transfer connection to Payments Canada. It is a **confidential** document. Recovery objectives and test results are held here so that the *ACSS Gateway System Overview* and *ACSS Gateway Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| ACSS Gateway RTO (recovery time objective) | 108 minutes |
| ACSS Gateway RPO (recovery point objective) | 92 seconds |

The ACSS Gateway RTO runs from the moment the incident manager declares a disaster to the point at which the day's file exchanges can be built, sent and received again. The ACSS Gateway RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The file transfer tier and the batch engine are deployed in both data centres, with the second data centre held warm. Batch files and control totals are replicated to the second site every minute and, because files are rebuilt from Current's queue, a missed exchange can be regenerated rather than restored. Failover repoints the secured connection to Payments Canada and then restarts the batch engine from the last control-total checkpoint.

## Dependencies

ACSS Gateway can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Current, as the source of outgoing items (see the *Current Disaster Recovery and Resilience Plan*)
- Tideline Network connection to Payments Canada (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Tidewater for posting incoming items
- The Payments Canada clearing desk for connection changes
- Cryptographic keys held under the *Cryptography and Key Management Standard*

## Recovery sequence

1. The incident manager declares a data-centre disaster and the EFT and Clearing lead confirms the next exchange cut-off.
2. Infrastructure and Cloud repoints the secured connection to the surviving data centre.
3. Application Engineering starts the validation tier and batch engine and reloads the last control-total checkpoint.
4. Outgoing files are rebuilt from Current and sent before the cut-off, and each is acknowledged by Payments Canada.
5. Incoming files are validated and posted, then reconciliation is run against settlement.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 18 March 2026
- **Scope:** a failover of the secured file connection and batch engine to the second data centre in a Payments Canada test window, with a rebuilt outgoing file and a received test file.
- **Result:** ACSS Gateway recovered in 112 minutes, over the objective (112 minutes against 108 minutes).
- **Observation:** Rebuilding the outgoing file was quick. The test ran over because the registered source address for the new site had to be confirmed by the Payments Canada clearing desk before the connection was accepted.

## Open gaps

1. Registration of the second site's source address with Payments Canada takes a manual request; the process is being pre-approved.
2. Recovery after loss of the secured file connection for more than one exchange cycle has not been tested.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027 and will start from a pre-registered address.
