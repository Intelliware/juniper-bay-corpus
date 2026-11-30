---
title: "Compass System Overview"
id: "compass-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-02-11
review: 2027-02-12
summary: "What Compass does (wealth), how it is built and run, and which systems it connects to."
systems: ["compass", "esb", "helm-iam", "lighthouse", "ballast", "tiller", "verity"]
products: ["financial-planning", "full-service-brokerage", "private-banking"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["compass-recovery-plan"]
related: ["compass-runbook", "lighthouse-system-overview", "ballast-system-overview", "tiller-system-overview", "verity-system-overview"]
---

# Compass System Overview

## Purpose

Compass is the advisor desktop for wealth: client households, financial plans, suitability and KYC records and portfolio proposals. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Advice and Planning | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Wealth advisors and investment counsellors.
- Private bankers.
- Compliance staff, who review suitability records.
- Portfolio managers using proposals.

## Architecture and hosting

Compass is a software-as-a-service advisor desktop. It holds household structure, financial plans, KYC and suitability records and portfolio proposals. Advisors sign in through Helm. Data is exchanged with Lighthouse, Ballast and Tiller through Slipway.

Compass is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Wealth** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lighthouse | Both | Household and relationship data |
| Ballast | In | Positions and valuations |
| Tiller | Both | Proposal models and orders for managed portfolios |
| Verity | Both | Digital identity checks |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Compass holds client financial details, suitability and KYC information. It is classified **Confidential – Client** and used within the *Suitability and Best Interest Standard*.

## Support and change

Application Engineering (Wealth Platforms) manages configuration and the provider contract. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Compass Operations Runbook*.

## Resilience

Compass's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Compass Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
