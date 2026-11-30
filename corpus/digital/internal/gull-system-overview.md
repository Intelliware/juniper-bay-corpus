---
title: "Gull System Overview"
id: gull-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Mobile Banking"
version: "3.0"
effective: 2026-04-20
review: 2027-04-20
summary: "What Gull, the Juniper Bay mobile app platform, does, how it is built and run, and what it connects to."
systems: [gull, api-gateway, mooring-idp, notify, wavelength, design-system, beacon, rewards-ledger, quay]
products: [mobile-app, spend-insights]
policies: [bcm-standard, change-mgmt-standard, digital-channel-standard]
refers_to: [gull-recovery-plan]
related: [gull-runbook, mobile-app-product-sheet, api-gateway-system-overview, notify-system-overview, mobile-app-platform-rebuild-charter]
---

# Gull System Overview

## Purpose

Gull is the Juniper Bay mobile app for iOS and Android and the backend platform behind it. It lets personal clients see accounts and cards, move money, pay bills, deposit cheques by photo, manage cards and alerts, and view investments. Gull is the bank's primary digital channel; it serves the 7.8 million active users reported in the annual report. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner; accepts risk for the platform |
| Head of Mobile Banking | Product and technology owner; release decisions |
| Head of Digital Products, Digital Banking | Product management, roadmap and the *Staff Operating Guide* |
| Head of Enterprise Architecture | Standards for the Causeway integration |
| Head of Infrastructure and Cloud | Runs the Skyward landing zone and clusters Gull sits on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Clients**, through the iOS and Android apps downloaded from the app stores.
- **Contact-centre agents**, who see a read-only mirror of the app experience in Chorus to guide a client through a task.
- **Digital support staff** in Mobile Banking, who use feature flags, release dashboards and the client journey monitor.

## Architecture and hosting

Gull is built in-house and hosted on the public cloud provider in the two Canadian regions managed by Skyward. The apps share a cross-platform codebase for most screens and use native modules for biometrics, cheque capture and push registration. The apps talk only to a backend-for-frontend layer, which in turn calls Causeway. The app never calls a core system directly.

Supporting services include a feature-flag service (used to switch features on and off per cohort and in emergencies), a session and device registration service, a content service for in-app messages and a configuration service that delivers settings to the apps. The visual design comes from Spindrift.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Causeway | Both | Every account, payment and product call |
| Mooring | Both | Login, multi-factor authentication, passkeys and session validation |
| Signal Flag | Both | Push registration; alerts raised by the bank |
| Wavelength | In | Personalized banners and next-best-actions |
| Beacon | Both | Real-time payment and fraud decisions for payments made in the app |
| Rewards Ledger | In | Points balance and redemption |
| Quay | In | Investment account views for clients of Wealth Management |

## Data

Gull stores device identifiers, preferences and cached content. Account and transaction data are not stored in the app backend beyond short-lived caches. Data is classified **Confidential – Client** under the *Data Classification and Handling Standard* and privacy requirements follow the *Enterprise Privacy Policy*.

## Support and change

Production changes follow the *Technology Change Management Standard*. App releases follow a two-week release train; each release is staged to a small percentage of devices and expanded when crash and error rates are within limits. Back-end changes use the standing change window on Sunday early morning, Eastern time. Daily operation, monitoring and escalation are in the *Gull Operations Runbook*.

## Resilience

Gull's recovery objectives, failover design and the results of its last recovery test are set out in the confidential *Gull Disaster Recovery and Resilience Plan*. The *Mobile App Platform Rebuild* programme will replace the app shell and backend-for-frontend layer; Gull remains the system of record for app configuration in the meantime.
