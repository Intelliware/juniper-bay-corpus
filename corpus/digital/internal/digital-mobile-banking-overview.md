---
title: "Mobile Banking: Unit Overview"
id: digital-mobile-banking-overview
division: digital
classification: internal
doc_type: unit-overview
owner: "Head of Mobile Banking"
version: "1.4"
effective: 2026-06-01
review: 2027-06-01
summary: "What the Mobile Banking unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [gull, notify]
products: [mobile-app]
related: [gull-system-overview, gull-runbook, notify-system-overview, digital-mobile-banking-procedure, mobile-app-platform-rebuild-charter]
---

# Mobile Banking: Unit Overview

## Mandate

Mobile Banking builds and runs the Juniper Bay mobile app and the Signal Flag notification platform. It is the largest unit in Digital Banking and is responsible for the experience of the bank's 7.8 million active app users, for the app's reliability and for the rebuild of its platform.

## Services

- Delivering the app on iOS and Android, including the two-week release train.
- Operating the Gull backend: the backend-for-frontend, session, feature flag and configuration services.
- Running Signal Flag: push, SMS and email alerts, templates and delivery monitoring.
- Maintaining the client journey monitor and the synthetic tests.
- Supporting contact-centre agents with a view of app behaviour in Chorus.
- Running first-line operational support for both systems.

## Teams

| Team | What it does |
|---|---|
| Everyday banking squads | Accounts, transfers, bill payments, cheque deposit |
| Cards and payments squad | Card controls, wallet and payment features |
| Wealth and rewards squad | Investment views and rewards integration |
| Platform team | Backend-for-frontend, feature flags, configuration |
| Notifications team | Signal Flag and templates |
| Quality and release engineering | Automation, device lab, release train |
| Site reliability | Monitoring, on-call, incident response |

## Key processes

- **Release management** following the *Staged App Release and Rollback Procedure*.
- **Incident management**: on-call response, with the *Gull Operations Runbook* and *Signal Flag Operations Runbook*.
- **Change management**: backend changes through the Change Advisory Board.
- **Store management**: responses to store reviews and handling of app store policy changes.
- **Accessibility**: every release passes the Spindrift accessibility checks.

## Systems used

Gull, Signal Flag, Causeway, Mooring, Spindrift, Wavelength, Beacon, Shipwright and Skyward. Recovery arrangements are in the *Gull Disaster Recovery and Resilience Plan* and the *Signal Flag Disaster Recovery and Resilience Plan*, both confidential.

## Service levels

| Service | Commitment |
|---|---|
| Severity 1 incident response | On-call engineer engaged within 15 minutes, 24 hours a day |
| Release cadence | Every second week, unless paused |
| Store review response | Within two business days |
| Fraud alert path | Monitored continuously; changes in the standing window only |

## Contacts

For operations, contact the Mobile Banking on-call engineer through the service desk. For product questions, contact the Head of Mobile Banking or the Head of Digital Products. For client complaints about the app, use the usual complaint channels under the *Complaint Handling Policy*.
