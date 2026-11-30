---
title: "Tiller System Overview"
id: "tiller-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-09-14
review: 2027-09-15
summary: "What Tiller does (wealth), how it is built and run, and which systems it connects to."
systems: ["tiller", "private-cloud", "ballast", "compass", "galleon"]
products: ["harbour-preservation", "harbour-income", "harbour-balanced", "harbour-growth", "harbour-equity"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["tiller-recovery-plan"]
related: ["tiller-runbook", "ballast-system-overview", "compass-system-overview", "galleon-system-overview"]
---

# Tiller System Overview

## Purpose

Tiller manages model portfolios and rebalancing for the Harbour managed portfolios and discretionary accounts. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Portfolio Solutions | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Portfolio managers for the Harbour portfolios.
- Advisors who see model portfolio results.
- Wealth operations staff.
- Compliance staff monitoring suitability drift.

## Architecture and hosting

Tiller is built in-house on **Drydock**. It loads holdings from Ballast, compares them with model portfolios and generates rebalancing orders. Model parameters come from the investment committee and are approved before release.

Tiller is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Wealth** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ballast | Both | Holdings in; orders out |
| Compass | Both | Proposals and model data |
| Galleon | Out | Orders for asset management accounts |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Tiller holds model portfolio definitions and client holdings. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Wealth Platforms). Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Tiller Operations Runbook*.

## Resilience

Tiller's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Tiller Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
