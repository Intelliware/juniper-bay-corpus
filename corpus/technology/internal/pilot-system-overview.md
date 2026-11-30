---
title: "Pilot System Overview"
id: "pilot-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-02-07
review: 2027-02-08
summary: "What Pilot does (credit decisioning), how it is built and run, and which systems it connects to."
systems: ["pilot", "private-cloud", "esb", "estuary", "bayline", "keelson", "cardinal", "bureau-gateway", "lighthouse"]
products: ["cash-back-card", "personal-loan", "personal-loc", "overdraft-protection"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["pilot-recovery-plan"]
related: ["pilot-runbook", "bayline-system-overview", "keelson-system-overview", "cardinal-system-overview", "bureau-gateway-system-overview"]
---

# Pilot System Overview

## Purpose

Pilot is the retail credit decision engine. It applies scorecards, policy rules and limit assignment for credit card, personal loan, line of credit and overdraft applications and for limit reviews. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Retail Credit Risk | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Credit analysts and Retail Credit Risk policy owners, who maintain rules and scorecards.
- Digital channel and branch applications that call it for instant decisions.
- Contact-centre and branch staff who see decision outcomes and referral reasons.
- Model Risk Management, which reviews scorecards before release.

## Architecture and hosting

Pilot is a vendor decision engine on **Drydock**. A stateless decision service calls the rules repository, the scorecards and the bureau data returned through Bureau Gateway. Machine-learning scores from Estuary are used as inputs where a model has been approved by the Model Risk Committee. Every decision is logged for audit and sent to Tributary.

Pilot is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Credit decisioning** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Bayline | In | Mortgage credit decision requests |
| Keelson | Both | Limit and account performance data for lending products |
| Cardinal | Both | Card application decisions and limit reviews |
| Bureau Gateway | Both | Credit report requests |
| Lighthouse | Out | Decision outcomes for the client view |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Pilot holds application data, bureau attributes and decision logs. It is classified **Confidential – Client**; the specific thresholds and cutoffs are in the *Retail Credit Policy* schedules, not in this document.

## Support and change

Application Engineering (Credit Decisioning) with vendor support. Rules releases follow the *Technology Change Management Standard* and the *Model Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Pilot Operations Runbook*.

## Resilience

Pilot's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Pilot Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
