---
title: "Lighthouse System Overview"
id: "lighthouse-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2025-11-03
review: 2026-11-04
summary: "What Lighthouse does (crm), how it is built and run, and which systems it connects to."
systems: ["lighthouse", "esb", "helm-iam", "tidewater", "bayline", "cardinal", "compass", "chorus", "wavelength"]
products: ["everyday-chequing", "premium-chequing", "credit-card"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["lighthouse-recovery-plan"]
related: ["lighthouse-runbook", "tidewater-system-overview", "bayline-system-overview", "cardinal-system-overview", "compass-system-overview"]
---

# Lighthouse System Overview

## Purpose

Lighthouse is the bank's customer relationship management platform and the 360-degree client view used by branch, contact-centre and advisor staff. It shows accounts, products, interactions, notes and next-best-action prompts. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Client Experience | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Branch staff and platform representatives.
- Contact-centre agents and supervisors.
- Wealth advisors and private bankers, for the wider household view.
- Marketing and servicing teams, who act on next-best-action prompts.

## Architecture and hosting

Lighthouse is a software-as-a-service customer relationship management platform operated by the provider in Canada. Juniper Bay configures objects, screens and workflows. The bank's integrations go through **Slipway**, which synchronizes account summaries from Tidewater, Cardinal and Bayline. Staff sign in through Helm single sign-on.

Lighthouse is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **CRM** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | In | Account summaries and balances |
| Bayline | In | Mortgage applications and status |
| Cardinal | In | Card account summaries |
| Compass | Both | Household and advisor relationship data |
| Chorus | Both | Screen pop and interaction logging |
| Wavelength | Both | Client context out; next-best-action prompts in |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Lighthouse holds client contact details, relationship and interaction history, notes and product summaries. It is classified **Confidential – Client**. Residency and handling requirements are in the *Enterprise Privacy Policy*.

## Support and change

Application Engineering (Client Platforms) manages configuration and integrations; the provider operates the service under a service agreement governed by the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Lighthouse Operations Runbook*.

## Resilience

Lighthouse's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Lighthouse Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
