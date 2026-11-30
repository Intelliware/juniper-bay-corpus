---
title: "Gangway System Overview"
id: onboard-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Digital Onboarding and Identity"
version: "2.6"
effective: 2026-04-06
review: 2027-04-06
summary: "What Gangway, the digital account opening platform, does, how it is built and run, and what it connects to."
systems: [onboard, verity, kyc-hub, tidewater, pilot, api-gateway]
products: [digital-onboarding, newcomer-package]
policies: [bcm-standard, kyc-standard, change-mgmt-standard]
refers_to: [onboard-recovery-plan]
related: [onboard-runbook, digital-onboarding-product-sheet, verity-system-overview, kyc-hub-system-overview, digital-digital-onboarding-and-identity-overview]
---

# Gangway System Overview

## Purpose

Gangway is the digital account opening platform. It lets a new or existing client open chequing, savings, cards and the newcomer package online, in the Gull app or on Shorefront, in about ten minutes. It collects the application, verifies identity through Verity, runs client due diligence through Mariner KYC, requests a credit decision from Pilot for card products and creates accounts in Tidewater. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Product owner for the account types sold |
| Chief Digital Officer | Business owner of the platform |
| Head of Digital Onboarding and Identity | Technology and operations owner |
| Chief Anti-Money Laundering Officer | Owner of the KYC rules Gangway applies |

## Users

Prospective and existing clients; branch and contact-centre staff, who can resume a saved application on a client's behalf; and Digital Onboarding and Identity analysts who handle applications held for manual review.

## Architecture and hosting

Gangway is built in-house and hosted on the public cloud provider. It is a workflow engine with configurable flows by product, a state store for in-progress applications and an orchestration layer for its downstream systems. Applications are saved at every step. Document images collected during identity verification are held by Verity and linked by reference; evidence needed for the audit trail is stored in the Juniper Bay evidence store as required by the *Know Your Client Standard*.

Flow steps: eligibility and consent, personal details, identity document capture and liveness, client due diligence, product selection and disclosures, credit decision where needed, account creation, welcome and funding.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Verity | Both | Identity verification requests and results |
| Mariner KYC | Both | Client due diligence, risk rating and screening outcomes |
| Pilot | Both | Credit decisions for card and credit products |
| Tidewater | Out | Account creation, through Causeway and Slipway |
| Signal Flag | Out | Application status notifications |

## Data

Gangway holds personal information, identity document metadata and application answers. These are classified **Confidential – Client** and retained under the *Records Management and Retention Policy*. Abandoned applications are purged on a schedule.

## Support and change

Changes follow the *Technology Change Management Standard*. Flow changes that alter disclosures or eligibility need approval from the product owner and Compliance. The *Gangway Operations Runbook* describes monitoring and the manual fallback.

## Resilience

Gangway's recovery objectives and test results are in the confidential *Gangway Disaster Recovery and Resilience Plan*. Identity verification depends on Verity, which has its own plan, and manual verification through branches is the agreed fallback.
