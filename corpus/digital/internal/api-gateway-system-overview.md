---
title: "Causeway System Overview"
id: api-gateway-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Enterprise Architecture"
version: "2.3"
effective: 2026-03-09
review: 2027-03-09
summary: "What Causeway, the enterprise API gateway, does, how it is built and run, and what it connects to."
systems: [api-gateway, gull, webbank, open-banking, esb, mooring-idp, cloud-platform, devops]
policies: [bcm-standard, change-mgmt-standard, cryptography-standard]
refers_to: [api-gateway-recovery-plan]
related: [api-gateway-runbook, gull-system-overview, webbank-system-overview, open-banking-system-overview, esb-system-overview]
---

# Causeway System Overview

## Purpose

Causeway is the enterprise API gateway. Every call from Gull and Shorefront to a back-end system, every call from an accredited third party to Openwater and every partner API passes through Causeway. It authenticates and authorizes callers, applies rate limits and quotas, routes requests to the right upstream, records an audit trail and translates between modern API conventions and the formats used by systems behind Slipway. It is a **resilience tier 1** system: if it fails, the digital channels fail.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner; the gateway's costs sit in Digital Banking |
| Head of Enterprise Architecture | Technology owner; API standards and gateway policy |
| Head of Cyber Security | Security policy, certificates and threat protection |
| Head of Infrastructure and Cloud | Hosting platform and clusters |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Channel engineering teams** in Mobile Banking, Online Banking and Open Banking, who publish and consume APIs through the developer portal.
- **Partner and accredited third-party developers**, who use a separate external portal and sandbox for Openwater.
- **Enterprise Architecture engineers**, who manage gateway policies as code.

## Architecture and hosting

Causeway is a vendor package, run on the public cloud provider's container platform in the two Canadian regions managed by Skyward. Both regions serve traffic. API definitions, routing, quotas, transformation and security policies are stored as code in Git on Shipwright, reviewed through pull requests and deployed by pipeline. Secrets and certificates are handled under the *Cryptography and Key Management Standard*.

Traffic flows from the channel to the edge, through the gateway, then either to a cloud-hosted service (Openwater, Wavelength connectors, Signal Flag) or via Slipway to the on-premises and mainframe systems such as Tidewater. The gateway validates the Mooring access token on every request.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gull, Shorefront | In | Channel API requests |
| Openwater | Both | Consent-checked data sharing requests from accredited third parties |
| Mooring | Out | Token validation and introspection |
| Slipway | Out | Requests to Tidewater and other core systems |
| Lookout | Out | Security events and audit logs |

## Data

Causeway does not store client data beyond short-lived caches and the audit log, which records caller, endpoint, status and latency, not request bodies. Logs are **Confidential – Client** under the *Data Classification and Handling Standard*.

## Support and change

All gateway policy changes go through the Change Advisory Board as normal changes, since a June 2026 incident showed that policy values can cause a client outage. Emergency changes need incident manager approval. The *Causeway Operations Runbook* describes monitoring and the peak-day controls.

## Resilience

Causeway's recovery objectives, regional failover and traffic shedding design and test results are in the confidential *Causeway Disaster Recovery and Resilience Plan*. A failure of Causeway is a failure of the channels, so its recovery takes precedence over theirs.
