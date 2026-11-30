---
title: "Helm System Overview"
id: helm-iam-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Cyber Security"
version: "3.1"
effective: 2026-01-16
review: 2027-01-16
summary: "What Helm does, how it manages workforce identity, access and privileged access and which systems it connects to."
systems: [helm-iam, crewlist, service-desk]
policies: [bcm-standard, change-mgmt-standard, data-classification, access-control-standard, info-security-policy]
refers_to: [helm-iam-recovery-plan]
related: [helm-iam-runbook, helm-iam-recovery-plan, crewlist-system-overview, service-desk-system-overview]
---

# Helm System Overview

## Purpose

Helm is the workforce identity and access management platform. It provides single sign-on for employees and contractors, handles access requests and approvals, runs periodic access certifications and vaults privileged credentials. It is how the *Access Control Standard* is enforced across the bank. If it is unavailable, employees can't sign in to most internal applications and privileged access for incident response is restricted. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Information Security Officer | Business owner; accepts risk for the platform |
| Head of Cyber Security | Owns access policy, certification and privileged access operations |
| Chief Human Resources Officer | Owner of joiner, mover and leaver data from Crewlist |
| Head of Cyber Security | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **All employees and contractors**, who sign in through it each day.
- **Application owners and managers** who approve access and complete certifications.
- **Privileged users** (infrastructure, database and mainframe administrators) who check out accounts.
- **Internal Audit** who review certification evidence.

## Architecture and hosting

Helm is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Helm is a vendor package on the Drydock private cloud. A single sign-on tier federates applications; a governance tier holds roles, access requests and certifications; and a privileged access tier vaults and rotates privileged credentials and records sessions. Joiner, mover and leaver events from Crewlist trigger role changes automatically, and tickets for manual provisioning are raised in Deckhand.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crewlist | In | Joiner, mover and leaver events and the organization structure |
| Deckhand | Both | Access request fulfilment tickets; approvals and completion status |

## Data

Helm holds user identities, role assignments, access request history, certification decisions and recorded privileged sessions. The data is classified **Confidential – Internal** and the session recordings are restricted to Cyber Security and Internal Audit. Credential vaults use hardware-protected keys under the *Cryptography and Key Management Standard*.

## Support and change

Cyber Security runs the platform and its support rota. Application owners are responsible for their own certifications. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Helm Operations Runbook*.

## Resilience

Helm is the key to the recovery of every other system, because privileged recovery access is granted through it; its own recovery plan includes a break-glass route for that reason. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Helm Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
