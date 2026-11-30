---
title: "Bureau Gateway System Overview"
id: bureau-gateway-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-04-27
review: 2027-04-27
summary: "What Bureau Gateway, the connectivity layer to the Canadian credit bureaus, does, how it is built and what it connects to."
systems: [bureau-gateway, pilot, fathom, verity, private-cloud]
policies: [privacy-policy, bcm-standard, change-mgmt-standard, retail-credit-policy, third-party-risk-policy]
refers_to: [bureau-gateway-recovery-plan]
related: [bureau-gateway-runbook, pilot-system-overview, verity-system-overview, fathom-system-overview, privacy-policy]
---

# Bureau Gateway System Overview

## Purpose

Bureau Gateway is the single controlled connection between Juniper Bay and the Canadian credit bureaus. It receives enquiry requests from the credit decision engine, the identity verification service and fraud scoring, formats them for each bureau, sends them, parses the responses into a common structure and returns them. It also applies consent checks, throttling and caching rules, and keeps an audit record of every enquiry. Centralising bureau traffic means consent, cost and privacy controls are enforced once.

It is a **resilience tier 2** system, but its effect is wide: a prolonged outage forces credit decisions into degraded mode.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner |
| Head of Retail Credit Risk Strategy | Bureau data use and degraded-mode rules |
| Chief Privacy Officer | Consent and permitted purposes |
| Head of Application Engineering | Technology owner |

## Architecture and hosting

Bureau Gateway is built in-house and runs on **Drydock**. Its parts are an API layer for callers, an adapter per bureau, a normaliser that maps each bureau's report to a common model, a response cache with a short, policy-defined time to live, and an audit store. The adapters authenticate to each bureau with certificates held under the *Cryptography and Key Management Standard*. Commercial credit enquiries use a separate adapter set, but the same audit and consent controls.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Pilot | In/Out | Credit report requests and normalised reports |
| Verity | In/Out | Bureau-based identity checks |
| Fathom | In/Out | Bureau attributes for fraud scoring |
| The credit bureaus | Both | Enquiries and reports |

## Users

Bureau Gateway is used by systems rather than people. Operations staff in Retail Credit Risk Strategy and the Privacy Office view audit reports. Technology support staff see enquiry metadata but not report contents.

## Data

Credit reports contain personal information and are handled under the *Enterprise Privacy Policy* and the *Retail Credit Policy*. Reports are cached for the permitted period only and are not copied into tickets or logs. Each enquiry records the purpose and the consent reference.

## Support and change

Changes follow the *Technology Change Management Standard*. Bureau-driven format changes are scheduled with the bureaus' calendars. The bureaus are managed under the *Third-Party Risk Management Policy*. Routine operation is in the *Bureau Gateway Operations Runbook*.

## Resilience

Recovery objectives and the latest test are in the confidential *Bureau Gateway Disaster Recovery and Resilience Plan*.
