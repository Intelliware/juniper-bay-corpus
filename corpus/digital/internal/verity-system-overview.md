---
title: "Verity System Overview"
id: verity-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Digital Onboarding and Identity"
version: "2.0"
effective: 2026-04-27
review: 2027-04-27
summary: "What Verity, the identity verification service, does, how it is built and run, and what it connects to."
systems: [verity, onboard, gull, kyc-hub, chorus, beacon]
policies: [bcm-standard, kyc-standard, third-party-risk-policy]
refers_to: [verity-recovery-plan]
related: [verity-runbook, onboard-system-overview, kyc-hub-system-overview, digital-digital-onboarding-and-identity-overview]
---

# Verity System Overview

## Purpose

Verity performs digital identity verification for the bank: capture and authentication of identity documents, biometric liveness checks and credit-bureau identity checks. It is used when a client opens an account in Gangway, when a client resets credentials in Gull and when the contact centre needs to verify a caller at higher risk. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner |
| Head of Digital Onboarding and Identity | Service owner and vendor relationship manager |
| Chief Anti-Money Laundering Officer | Owner of identity assurance levels used for KYC |
| Head of Third-Party Risk Management | Provider risk assessment |

## Users

Gangway and Gull call Verity programmatically. Chorus uses it for caller verification workflows. Analysts in Digital Onboarding and Identity use its console to review cases that automatic verification could not resolve.

## Architecture and hosting

Verity is software as a service operated by an external provider and is hosted in Canadian regions with data residency in Canada. Juniper Bay integrates through the provider's SDK in the apps and a server-to-server API from Gangway. The SDK captures the document and a selfie video and sends them directly to the provider. The result, a score and the reasons for it return to Gangway. Verification evidence is stored in the Juniper Bay evidence store.

The provider is a material third-party arrangement under the *Third-Party Risk Management Policy*, with annual assessment, audit rights, an exit plan and incident notification obligations.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gangway | Both | Verification sessions, results and evidence references |
| Gull | Both | SDK capture and credential reset verification |
| Mariner KYC | Out | Identity assurance results |
| Chorus | Both | Caller verification workflows |
| Beacon | Out | Identity risk signals |

## Data

Identity images, biometric templates and personal data are **Confidential – Client** under the *Data Classification and Handling Standard* and are sensitive personal information under privacy law. Retention of images at the provider is limited under the contract; the bank holds the evidence it needs under the *Records Management and Retention Policy*. The Privacy Office reviewed the arrangement.

## Support and change

Provider changes are announced through a release notes feed and tested in a pre-production environment before the bank adopts them. Bank-side changes follow the *Technology Change Management Standard*.

## Resilience

The recovery objectives the bank requires of the provider, the manual fallback and the results of the latest failover test are in the confidential *Verity Disaster Recovery and Resilience Plan*. The *Digital Identity and Passkeys* programme will reduce reliance on identity document checks for existing clients.
