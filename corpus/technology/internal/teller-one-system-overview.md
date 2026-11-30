---
title: "Teller One System Overview"
id: "teller-one-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-06-06
review: 2027-06-07
summary: "What Teller One does (branch), how it is built and run, and which systems it connects to."
systems: ["teller-one", "private-cloud", "network", "esb", "tidewater", "lighthouse", "vaultline", "anchor"]
products: ["everyday-chequing", "premium-chequing", "safe-deposit"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["teller-one-recovery-plan"]
related: ["teller-one-runbook", "tidewater-system-overview", "lighthouse-system-overview", "vaultline-system-overview", "anchor-system-overview"]
---

# Teller One System Overview

## Purpose

Teller One is the branch platform for cash transactions, account opening and service requests. It is the screen tellers and platform representatives use for most daily branch work. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Branch Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Tellers and platform representatives in the branch network.
- Branch managers, for balancing and exception reports.
- Cash centre staff, through the Vaultline integration.
- Branch Operations support.

## Architecture and hosting

Teller One is a licensed vendor package running on **Drydock**. Branch workstations connect over the Tideline Network branch WAN to the application servers in the two primary data centres. Transactions are posted to Tidewater through Slipway. A local cache supports a limited offline stand-in mode.

Teller One is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Branch** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | Both | Account inquiry and cash transactions |
| Lighthouse | Both | Client lookups and service requests |
| Vaultline | Out | Branch cash positions and orders |
| Anchor | Out | Branch cash and teller journal postings |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Teller One holds transaction journals, teller identities and cached account data used in offline mode. It is classified **Confidential – Client**. Teller access is controlled through Helm role profiles under the *Access Control Standard*.

## Support and change

Application Engineering (Branch Platforms) supports the application; the Tideline Network team supports branch circuits. First contact is the service desk in Deckhand. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Teller One Operations Runbook*.

## Resilience

Teller One's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Teller One Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
