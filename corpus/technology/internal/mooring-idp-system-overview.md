---
title: "Mooring System Overview"
id: mooring-idp-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Cyber Security"
version: "3.2"
effective: 2026-03-09
review: 2027-03-09
summary: "What Mooring does, how it authenticates clients and which digital and contact-centre systems depend on it."
systems: [mooring-idp, gull, webbank, portside, chorus, open-banking]
products: [mobile-app, online-banking, open-banking-connect]
policies: [bcm-standard, change-mgmt-standard, data-classification, access-control-standard, digital-channel-standard, cryptography-standard]
refers_to: [mooring-idp-recovery-plan]
related: [mooring-idp-runbook, mooring-idp-recovery-plan, gull-system-overview, webbank-system-overview, portside-system-overview]
---

# Mooring System Overview

## Purpose

Mooring is the client identity platform. It handles login, multi-factor authentication, session management and token issuance for the mobile app, online banking, the contact centre, business banking and open banking. If it is unavailable, clients can't log in to any digital channel and contact-centre agents can't authenticate callers through the standard process. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner for the client experience; accepts risk for the platform |
| Chief Information Security Officer | Policy owner for authentication and fraud-resistant login |
| Head of Digital Onboarding and Identity | Authentication journeys, enrolment and step-up rules |
| Head of Cyber Security | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Clients** logging in through the mobile app, online banking and business banking.
- **Contact-centre agents** who authenticate callers through Chorus.
- **Open banking partners** whose consent and tokens are managed through Mooring.
- **Cyber Security** who manage policies and monitor login attacks.

## Architecture and hosting

Mooring is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Mooring is a vendor package on the Drydock private cloud, deployed as an active cluster in both data centres. An authentication tier validates credentials and one-time passcodes and delivers push approvals; a session tier issues and validates tokens; a directory tier holds client credentials and enrolments. Rate limiting and bot detection sit in front. Login signals go to Beacon for fraud scoring.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gull | Both | Mobile login, biometric and passcode flows; tokens issued |
| Shorefront | Both | Online and business banking login and sessions |
| Portside | Both | Business banking sessions and entitlement lookups |
| Chorus | Both | Caller authentication in the contact centre |
| Openwater | Both | Consent authentication and token issuance for connected apps |

## Data

Mooring holds credential hashes, device bindings, enrolment records and session logs. Credential hashes and secrets are protected under the *Cryptography and Key Management Standard*; the data is classified **Confidential – Client**. Authentication logs go to Lookout.

## Support and change

Cyber Security runs the platform with the vendor. A 24-hour on-call rota covers login incidents because authentication faults are visible to clients immediately. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Mooring Operations Runbook*.

## Resilience

No digital channel works without Mooring, so it is recovered before the channels that depend on it. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Mooring Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
