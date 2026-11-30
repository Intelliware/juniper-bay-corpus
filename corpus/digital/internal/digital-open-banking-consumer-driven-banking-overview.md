---
title: "Open Banking (consumer-driven banking): Unit Overview"
id: digital-open-banking-consumer-driven-banking-overview
division: digital
classification: internal
doc_type: unit-overview
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.2"
effective: 2026-06-15
review: 2027-06-15
summary: "What the Open Banking (consumer-driven banking) unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [open-banking, api-gateway]
products: [open-banking-connect]
related: [open-banking-system-overview, open-banking-runbook, digital-open-banking-consumer-driven-banking-procedure, open-banking-launch-charter]
---

# Open Banking (consumer-driven banking): Unit Overview

## Mandate

Open Banking (consumer-driven banking) enables Juniper Bay clients to share their account data safely with accredited third-party apps under Canada's consumer-driven banking framework, and to manage and withdraw that permission at any time. The unit builds and runs Openwater, prepares the bank for accredited partners and delivers the Open Banking Launch programme.

## Services

- Operating Openwater, the consent and data-sharing platform, during the pilot and, later, in production.
- Building the consent journey and dashboard in Gull and Shorefront.
- Onboarding accredited third parties technically and operationally.
- Monitoring consent integrity and partner behaviour.
- Handling consent-related questions, disputes and complaints with Consumer Protection and Complaints Oversight.
- Representing the bank in industry technical working groups.

## Teams

| Team | What it does |
|---|---|
| Consent platform | Consent service, ledger and revocation handling |
| Data sharing APIs | Endpoints and data mapping with Tidewater and other systems |
| Partner onboarding | Technical onboarding, sandbox and certification |
| Client experience | Consent screens, dashboard and notifications |
| Operations and monitoring | On-call, reconciliation and partner support |

## Key processes

- **Accredited third-party onboarding** under the *Accredited Third-Party Onboarding Procedure*.
- **Daily consent reconciliation** between the ledger and the audit export.
- **Revocation handling**: a revoked consent stops all sharing immediately.
- **Privacy impact reviews** for each new data category, with the Privacy Office.
- **Incident handling** with the *Openwater Operations Runbook*.

## Systems used

Openwater, Causeway, Mooring, Tidewater through Slipway, Gull, Shorefront and Signal Flag. Recovery is described in the confidential *Openwater Disaster Recovery and Resilience Plan*.

## Service levels

| Service | Commitment |
|---|---|
| Revocation | Takes effect immediately for new requests |
| Partner technical onboarding questions | Answered within two business days |
| Severity 1 incident response | On-call engineer engaged within 15 minutes |

## Contacts

Partner questions go to the partner onboarding team's mailbox. Client questions go through the contact centre and the consent dashboard help. Privacy questions go to the Privacy Office.
