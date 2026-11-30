---
title: "Spindrift System Overview"
id: design-system-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Design System and Accessibility"
version: "2.1"
effective: 2026-06-29
review: 2027-06-29
summary: "What Spindrift, the Juniper Bay design system, includes, how it is built and run, and how channels adopt it."
systems: [design-system, gull, webbank]
policies: [digital-channel-standard, accessibility-policy]
related: [digital-design-system-and-accessibility-overview, digital-design-system-and-accessibility-procedure, accessibility-digital, gull-system-overview, webbank-system-overview]
---

# Spindrift System Overview

## Purpose

Spindrift is the Juniper Bay design system: the components, design tokens, patterns and guidance used to build the bank's web and mobile interfaces. Its purpose is consistency, speed and accessibility. A component taken from Spindrift carries the accessibility behaviour required by the *Digital Channel Security and Accessibility Standard*, so a team that uses it does not rebuild that behaviour. Spindrift is a **resilience tier 4** system; an outage affects the build pipeline, not clients.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner |
| Head of Design System and Accessibility | Service owner; contribution model and releases |
| Heads of Mobile Banking and Online Banking | Primary consuming teams |
| Head of Inclusion and Accessibility, Human Resources | Alignment with the *Accessibility Policy* |

## Users

Designers use the design library; front-end engineers use the code packages; content designers use the writing guidelines; accessibility specialists use the conformance test suites. Any team in the bank that builds a client-facing interface can adopt Spindrift.

## Architecture and hosting

Spindrift is built in-house. Design tokens (colour, spacing, type, motion) are defined once and generated for web and mobile. Web components and mobile components are published as versioned packages through the Shipwright artifact registry, and the documentation site is hosted on the public cloud provider. Each component has a specification, accessibility notes, tests, and a usage example.

Components are tested automatically for contrast, keyboard operation, screen reader labels and reduced-motion behaviour, and manually with assistive technologies before release.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gull | Out | Mobile components and tokens |
| Shorefront | Out | Web components and tokens |
| Shipwright | Both | Packages, build pipelines and scans |
| Wavelength | Out | Placement templates that match the visual language |

## Data

Spindrift holds no client data. Its usage analytics record package adoption by team.

## Support and change

Changes follow a contribution process: a proposal, a design review, a build with tests, accessibility review and a release note. Breaking changes need a deprecation notice of one release cycle. The Design System and Accessibility team publishes a monthly release.

## Resilience

An unavailable documentation site does not affect running channels. Package registry outages are covered by the Shipwright runbook. No separate recovery plan is held.
