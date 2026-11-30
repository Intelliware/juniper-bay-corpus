---
title: "Lifeline System Overview"
id: "lifeline-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-02-13
review: 2027-02-14
summary: "What Lifeline does (insurance), how it is built and run, and which systems it connects to."
systems: ["lifeline", "esb", "claimsdesk", "anchor", "lighthouse"]
products: ["term-life", "health-dental", "travel-medical"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["lifeline-recovery-plan"]
related: ["lifeline-runbook", "claimsdesk-system-overview", "anchor-system-overview", "lighthouse-system-overview"]
---

# Lifeline System Overview

## Purpose

Lifeline is the policy administration platform for life, health and travel insurance products. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Insurance | Business owner; accepts risk for the platform |
| Chief Operating Officer, Juniper Bay Insurance | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Insurance policy administrators.
- Underwriters.
- Advisors who sell insurance.
- Compliance staff.

## Architecture and hosting

Lifeline is a software-as-a-service policy administration platform for life, health and travel insurance. Juniper Bay Insurance configures products and rules. Integrations run through Slipway.

Lifeline is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Insurance** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| ClaimsDesk | Both | Policy and coverage data in; claims in |
| Anchor | Out | Premium and commission accounting |
| Lighthouse | Out | Policy summaries |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Lifeline holds policyholder and health-related information. It is classified **Confidential – Client** and handled under the *Enterprise Privacy Policy*.

## Support and change

Application Engineering (Insurance Platforms) manages the provider. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Lifeline Operations Runbook*.

## Resilience

Lifeline's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Lifeline Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
