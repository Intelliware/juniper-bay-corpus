---
title: "Lookout System Overview"
id: lookout-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Cyber Security"
version: "3.1"
effective: 2026-08-02
review: 2027-08-02
summary: "What Lookout does, how it collects and analyses security events and which systems it connects to."
systems: [lookout, helm-iam, service-desk]
policies: [bcm-standard, change-mgmt-standard, data-classification, info-security-policy, incident-mgmt-standard, vuln-mgmt-standard]
refers_to: [lookout-recovery-plan]
related: [lookout-runbook, lookout-recovery-plan, helm-iam-system-overview, service-desk-system-overview]
---

# Lookout System Overview

## Purpose

Lookout is the security information and event management platform and the Security Operations Centre's detection and response tooling. It collects logs and telemetry from the bank's systems, correlates them against detection rules, raises alerts, supports investigation and automates containment actions. If it is unavailable, the Security Operations Centre loses visibility, and the bank must compensate with manual checks. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Information Security Officer | Business owner; accepts risk for the platform |
| Head of Cyber Security | Runs the Security Operations Centre and detection engineering |
| Chief Operating and Technology Officer | Sponsor for the cyber risk programme |
| Head of Cyber Security | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Security Operations Centre analysts** triaging and investigating alerts.
- **Threat hunters and detection engineers** writing rules and searches.
- **Incident managers** who use the platform's timelines during an incident.
- **Internal Audit and Compliance** who request evidence.

## Architecture and hosting

Lookout is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Lookout is a vendor package on the Drydock private cloud. Collectors in each data centre and cloud region forward logs to an ingestion tier that parses and indexes events; a correlation tier applies detection rules; and an orchestration tier runs playbooks such as disabling an account in Helm or opening an incident in Deckhand. Data older than the hot retention period moves to cheaper storage.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Helm | Both | Authentication and privileged session events in; account disable and session kill actions out |
| Deckhand | Both | Security incident tickets out; ticket status in |

## Data

Lookout indexes security logs from servers, networks, applications and endpoints, which include personal and operational data. It is classified **Confidential – Internal** with restricted access, and its retention follows the *Records Management and Retention Policy* and the *Information Security Policy*. Access is audited.

## Support and change

Cyber Security runs the platform with the vendor, and the Security Operations Centre works around the clock. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Lookout Operations Runbook*.

## Resilience

Lookout is a detective control, so a short outage doesn't stop banking, but extended loss of visibility raises risk and must be covered by compensating controls. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Lookout Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
