---
title: "ClaimsDesk System Overview"
id: "claimsdesk-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2025-12-01
review: 2026-12-02
summary: "What ClaimsDesk does (insurance), how it is built and run, and which systems it connects to."
systems: ["claimsdesk", "esb", "lifeline", "creditor-link", "current", "anchor"]
products: ["creditor-mortgage", "creditor-loc", "card-balance-protection", "term-life", "health-dental", "travel-medical"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["claimsdesk-recovery-plan"]
related: ["claimsdesk-runbook", "lifeline-system-overview", "creditor-link-system-overview", "current-system-overview", "anchor-system-overview"]
---

# ClaimsDesk System Overview

## Purpose

ClaimsDesk handles claims intake, adjudication and payment for creditor, life, health and travel insurance. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Insurance | Business owner; accepts risk for the platform |
| Head of Claims | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Claims adjusters.
- Claims payment staff.
- Customer service staff.
- Compliance staff.

## Architecture and hosting

ClaimsDesk is a software-as-a-service claims platform operated by the provider in Canada. It supports intake, adjudication, payment and recovery for creditor, life, health and travel insurance.

ClaimsDesk is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Insurance** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lifeline | Both | Policy coverage in; claims out |
| Creditor Link | In | Creditor insurance enrolment |
| Current | Out | Claim payment instructions |
| Anchor | Out | Claim accounting |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

ClaimsDesk holds claims, medical and financial information. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Insurance Platforms) manages the provider. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *ClaimsDesk Operations Runbook*.

## Resilience

ClaimsDesk's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *ClaimsDesk Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
