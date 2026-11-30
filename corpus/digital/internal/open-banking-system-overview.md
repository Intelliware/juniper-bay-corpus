---
title: "Openwater System Overview"
id: open-banking-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.4"
effective: 2026-05-25
review: 2027-05-25
summary: "What Openwater, the consumer-driven banking platform, does, how it is built and run, and what it connects to."
systems: [open-banking, api-gateway, mooring-idp, tidewater, gull, webbank]
products: [open-banking-connect]
policies: [bcm-standard, privacy-policy, change-mgmt-standard]
refers_to: [open-banking-recovery-plan]
related: [open-banking-runbook, open-banking-connect-product-sheet, api-gateway-system-overview, open-banking-launch-charter, digital-open-banking-consumer-driven-banking-overview]
---

# Openwater System Overview

## Purpose

Openwater is the platform through which Juniper Bay takes part in Canada's consumer-driven banking framework (open banking). It lets a client give an accredited third party permission to read their account data, manages that consent and enforces it on every data request. Openwater is built so that a client can see, change and revoke every consent in the Gull app and on Shorefront. It supports the Connected Apps product and is a **resilience tier 2** system at present.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner; accountable for the Open Banking Launch programme |
| Head of Open Banking (consumer-driven banking) | Technology and operations owner |
| Chief Privacy Officer | Owner of consent and data minimization requirements |
| Chief Compliance Officer | Owner of regulatory obligations and the framework's accreditation checks |
| Head of Enterprise Architecture | Standards for the external API surface through Causeway |

## Users

Accredited third parties' applications call the data-sharing APIs, which the bank only serves after verifying the party's accreditation. Clients use the consent journey in Gull and Shorefront. Open Banking operations analysts handle partner onboarding, consent disputes and complaints that relate to data sharing.

## Architecture and hosting

Openwater is built in-house on the public cloud provider. It contains a consent service and ledger, a data-sharing API layer, a cache of the accredited-party registry and an audit store. External calls arrive only through Causeway, which authenticates the party and enforces quotas. For every data request Openwater checks the consent: who is asking, for what data, for how long and whether it is still active. It then retrieves only the data covered, through Causeway and Slipway from Tidewater and other systems.

The design follows the principles of data minimization and client control. A revocation must stop all further data sharing; this is the platform's most critical behaviour.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Causeway | Both | All external and internal API traffic |
| Mooring | Both | Client authentication in the consent journey |
| Tidewater | In | Account and transaction data to be shared, via Slipway |
| Gull, Shorefront | Both | The consent dashboard and notifications |
| Signal Flag | Out | Consent confirmations and reminders |

## Data

Openwater holds consent records, audit logs and short-lived data caches. Consent records are **Confidential – Client** under the *Data Classification and Handling Standard*, and the audit log is append-only. The Privacy Office signed off the privacy impact assessment for the pilot; further items were closed before launch.

## Support and change

Changes follow the *Technology Change Management Standard*. Changes touching consent logic require Privacy Office and Compliance review. The *Openwater Operations Runbook* describes monitoring and incident handling.

## Resilience

Recovery objectives and failover design, including how revocations are protected during recovery, are in the confidential *Openwater Disaster Recovery and Resilience Plan*. The *Open Banking Launch* programme will confirm the platform's resilience tier at launch.
