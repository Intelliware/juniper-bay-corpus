---
title: "Shorefront System Overview"
id: webbank-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Online Banking"
version: "3.2"
effective: 2026-04-27
review: 2027-04-27
summary: "What Shorefront, the online banking web application, does, how it is built and run, and what it connects to."
systems: [webbank, api-gateway, mooring-idp, beacon, wavelength, design-system]
products: [online-banking]
policies: [bcm-standard, change-mgmt-standard, digital-channel-standard]
refers_to: [webbank-recovery-plan]
related: [webbank-runbook, online-banking-product-sheet, gull-system-overview, api-gateway-system-overview]
---

# Shorefront System Overview

## Purpose

Shorefront is the Juniper Bay online banking web application for personal clients. It offers account views, statements, transfers, bill payments, payee management, document delivery, tax slips and account settings. Many clients use it alongside the Gull app, and it is the preferred channel for larger or more complex tasks. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner |
| Head of Online Banking | Product and technology owner |
| Head of Digital Products, Digital Banking | Product management |
| Head of Infrastructure and Cloud | Hosting platform |
| Head of Cyber Security | Web security controls and content delivery |

## Users

Personal clients through desktop and mobile browsers; contact-centre agents who view a client-facing mirror in Chorus; and Online Banking support staff who use the admin console to manage content banners, maintenance pages and feature flags.

## Architecture and hosting

Shorefront is built in-house and hosted on the public cloud provider in two Canadian regions through Skyward. It consists of a server-rendered web front end, a session service, a document and statement viewer, a content management layer and a static asset layer behind a content delivery network. It uses Spindrift components for web, which carry the accessibility patterns required by the *Digital Channel Security and Accessibility Standard*.

Like Gull, Shorefront never calls a core system directly. Every account, payment and statement request goes through Causeway. Authentication, multi-factor authentication and session control are provided by Mooring.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Causeway | Both | Account, payment, payee and document calls |
| Mooring | Both | Login, step-up authentication and session state |
| Beacon | Both | Real-time payment and fraud decisioning for payments from Shorefront |
| Wavelength | In | Personalized banners and content |
| Signal Flag | Out | Alert preferences and confirmations |

## Data

Shorefront stores session state, payee lists, preferences and rendered statement metadata. Statements themselves are retrieved from the document store. Data is **Confidential – Client** under the *Data Classification and Handling Standard*.

## Support and change

Changes follow the *Technology Change Management Standard*. Front-end releases happen weekly on weekday evenings after peak; backend changes use the standing Sunday early morning window. The *Shorefront Operations Runbook* describes monitoring, maintenance page handling and escalation.

## Resilience

Shorefront's recovery objectives, standby design and recent test result are in the confidential *Shorefront Disaster Recovery and Resilience Plan*. Shorefront shares its dependency on Causeway and Mooring with Gull, and a failure of either affects both channels.
