---
title: "Convoy System Overview"
id: vendor-risk-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-04-27
review: 2027-04-27
summary: "What Convoy, the third-party risk management system, does, how it is hosted and what it connects to."
systems: [vendor-risk, procure, oprisk-grc]
policies: [third-party-risk-policy, procurement-policy, cloud-standard, data-classification]
related: [procure-system-overview, oprisk-grc-system-overview, third-party-risk-policy, procurement-policy, legal-matters-system-overview]
---

# Convoy System Overview

## Purpose

Convoy holds the bank's inventory of suppliers and the assessments that Third-Party Risk Management performs on them. It records each third party and the services it provides, rates criticality and inherent risk, issues due diligence questionnaires, stores the evidence returned, tracks the findings and tracks ongoing monitoring (financial health, security ratings, certifications and concentration). It is the main evidence for the *Third-Party Risk Management Policy* and for the bank's compliance with OSFI Guideline B-10. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Business owner |
| Head of Third-Party Risk Management | Process owner; criticality and tiering methodology |
| Head of Procurement and Strategic Sourcing | Co-owner of the supplier lifecycle |
| Head of Application Engineering | Technology owner |

## Users

Third-Party Risk analysts, Procurement category managers, supplier relationship owners in each division who answer questions and approve remediation, Information Security assessors, Privacy Office reviewers and Internal Audit (read-only). Supplier contacts reach the questionnaire portal with limited, time-boxed access.

## Architecture and hosting

Convoy is a software-as-a-service application hosted by the vendor in Canada, with a supplier portal for questionnaires. Application Engineering configures the questionnaires, workflows and rating logic; the criticality scale is defined by the Third-Party Risk Management team and published in the policy. Monitoring feeds are sourced by the vendor from external providers and loaded as risk signals.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Provisioner | Both | New supplier requests and contract data in; due diligence status and criticality out, controlling onboarding |
| Bulwark | Both | Third-party issues, incidents and risk ratings |

Convoy also receives exit plan and concentration data used in the third-party section of the operational resilience reporting.

## Data

Convoy holds supplier information, assessment results and evidence, some of which is commercially sensitive or contains security architecture detail. Access to evidence is limited to the assessment team and the relationship owner. Data is classified under the *Data Classification and Handling Standard*.

## Support and change

Releases follow the vendor's schedule. Changes to the rating logic need the Head of Third-Party Risk Management and, where they affect the tiering of critical suppliers, the Enterprise Risk Committee. Support requests go through Deckhand.

## Resilience

Convoy relies on the vendor's resilience commitments, reviewed annually by Technology Resilience. As a tier 3 system it has no separate Juniper Bay disaster recovery plan. A short outage delays assessments but doesn't affect live services.
