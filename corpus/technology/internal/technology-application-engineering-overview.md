---
title: "Application Engineering: Unit Overview"
id: "technology-application-engineering-overview"
division: "technology"
classification: "internal"
doc_type: "unit-overview"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-03-09
review: 2027-03-09
summary: "What the Application Engineering unit does: mandate, services, teams, processes, systems and contacts."
systems: [devops, tidewater, current]
related: [sdlc-standard, technology-application-engineering-procedure, tidewater-system-overview, technology-operating-model]
---

# Application Engineering: Unit Overview

## Mandate

Application Engineering builds, integrates and supports the business applications that run Juniper Bay, from core deposits (Tidewater) and lending (Keelson, Pilot) to payments (Current), trading and finance. It owns the Shipwright software delivery platform and is the technology owner for most business applications, working with business owners in each division.

## Services

- **Application development and enhancement.** Custom build, configuration of vendor packages and integration.
- **Application support.** Third-line support for incidents and problems, and monitoring of application health.
- **Release engineering.** Pipelines, environments and release management on Shipwright.
- **Vendor management (technical).** Technical oversight of vendor package upgrades and software-as-a-service integrations.
- **Quality engineering.** Automated testing, performance testing and test data.
- **Application lifecycle.** Upgrades, end-of-support planning and retirement.

## Teams

Teams are aligned to business domains: Retail Banking Applications, Commercial and Cash Management Applications, Wealth Applications, Payments Applications, Capital Markets Applications, Insurance and Compliance Applications, Corporate and Finance Applications. Cross-cutting teams cover Shipwright Platform Engineering, Quality Engineering and Release Management.

## Key processes

Production release readiness (see the *Production Release Readiness Procedure*); secure development under the *Secure Software Development Standard*; change records through the Change Advisory Board; application recovery plan maintenance with Technology Resilience; and end-of-support tracking.

## Systems used

Shipwright (source control, build, deploy, test automation), Deckhand for tickets and changes, Lookout for application logging and security monitoring, and Bulwark for risk records.

## Service levels

Severity 1 incidents have a technical lead engaged within fifteen minutes around the clock for tier 1 systems. Severity 3 defects are triaged within two working days. Release pipelines are targeted for availability during business hours.

## Contacts

Business teams contact their technology partner in the relevant domain. Incident reports go to the service desk. Delivery questions go to the unit's delivery management office.
