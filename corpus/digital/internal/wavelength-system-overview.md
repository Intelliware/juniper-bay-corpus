---
title: "Wavelength System Overview"
id: wavelength-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Personalization and Digital Marketing"
version: "1.6"
effective: 2026-06-15
review: 2027-06-15
summary: "What Wavelength, the personalization and next-best-action engine, does, how it is built and run, and what it connects to."
systems: [wavelength, gull, webbank, lighthouse, tributary, estuary, pilot]
policies: [ai-use-policy, privacy-policy, data-classification]
related: [digital-personalization-and-digital-marketing-overview, gull-system-overview, digital-incident-review-06, spend-insights-operating-guide]
---

# Wavelength System Overview

## Purpose

Wavelength is the personalization and next-best-action engine for Juniper Bay's digital channels and the contact centre. It decides which banners, messages and offers to show a client in Gull, Shorefront and, in a pilot, to agents through Lighthouse, based on the client's relationship, behaviour and consent. It is a **resilience tier 3** system: if it fails, channels show default content.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner |
| Head of Personalization and Digital Marketing | Service owner; campaign operations |
| Product owners in each business | Owners of eligibility rules for their offers |
| Chief Data and Analytics Officer | Owner of the data feeds and models Wavelength uses |
| Chief Privacy Officer | Owner of consent and use-of-data rules |

## Users

Marketing and product staff configure audiences, content and rules in the Wavelength console. Digital channel engineers integrate placements. Contact-centre agents see recommendations in Lighthouse when the pilot is active. Clients see the results as banners and in-app messages.

## Architecture and hosting

Wavelength is a software as a service product with Juniper Bay hosting the connectors in the public cloud. It uses client attributes from Tributary governed datasets, event streams from Gull and Shorefront and propensity scores from models in Estuary. The decision call is made at display time with a strict timeout; if it times out the channel shows default content.

Offers that involve credit must pass an eligibility check owned by the product owner before they are shown. Models are inventoried under the *Model Risk Management Policy* and the *Responsible AI Policy*.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gull, Shorefront | Both | Placement requests and responses; click and impression events |
| Tributary | In | Governed client attributes and eligibility feeds |
| Estuary | In | Model scores |
| Lighthouse | Out | Recommendations to agents in the pilot |
| Pilot | In | Credit eligibility signals |

## Data

Wavelength uses personal information under the consents recorded in the bank's consent model. Clients flagged as vulnerable are excluded from promotional offers under the *Fair Treatment of Customers and Vulnerable Clients Policy*. Data is **Confidential – Client**; the *Enterprise Privacy Policy* governs use.

## Support and change

Campaign changes follow the campaign approval procedure of Personalization and Digital Marketing. Since September 2026, eligibility rules require a named product owner approval and freshness checks on feeds. Platform changes follow the *Technology Change Management Standard*.

## Resilience

Wavelength is tier 3; no separate recovery plan is held. The channels degrade to default content, and the business accepts that outage for up to a day.
