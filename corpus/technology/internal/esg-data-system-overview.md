---
title: "Greenwater System Overview"
id: esg-data-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "1.3"
effective: 2026-03-30
review: 2027-03-30
summary: "What Greenwater, the sustainability and climate data system, does, how it is hosted and what it connects to."
systems: [esg-data, tributary, ledgerline]
policies: [sustainability-policy, climate-risk-policy, data-governance-policy, cloud-standard]
related: [tributary-system-overview, ledgerline-system-overview, sustainability-policy, climate-risk-policy, data-governance-policy]
---

# Greenwater System Overview

## Purpose

Greenwater is the bank's sustainability and climate data system. It calculates the operational emissions from energy use, travel and facilities, estimates the financed emissions of the lending and investment portfolios using the accounting methodology the bank has adopted, holds the sustainability metrics used in the annual report and climate disclosures, and manages the review and sign-off workflow for those disclosures. It supports the *Sustainability and Climate Disclosure Policy* and the *Climate Risk Management Policy*. It is a **resilience tier 4** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President and Chief Executive Officer | Executive owner for the Corporate Office |
| Head of Sustainability | Business owner; metrics definitions and disclosure |
| Head of Climate and Environmental Risk | User of financed emissions and scenario results |
| Head of Data and Analytics (including AI) | Technology owner |
| Head of Financial Reporting | Control over data used in published figures |

## Users

The Sustainability team, Climate and Environmental Risk, Financial Reporting, Investor Relations and the divisions that contribute data. Business data owners confirm their inputs each quarter before the disclosure workflow starts.

## Architecture and hosting

Greenwater is a software-as-a-service platform hosted by the vendor in Canada, with sign-on through Helm. It has data connectors and a calculation engine that applies emission factors, a financed emissions module that attributes borrower and investee emissions to the bank's exposure, and a disclosure workflow with evidence links. Emission factor sets and their sources are versioned, and any restated figure is traced to the version used.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tributary | In | Exposure, balance and client sector data used for financed emissions |
| Ledgerline | Both | Financial data in; published sustainability metrics aligned with the annual report |

## Data

Greenwater holds portfolio exposure data summarised by borrower and sector, and the emissions data of borrowers where it is available. Borrower-level data can be commercially sensitive and is restricted to the Sustainability and Climate Risk teams. Data is classified under the *Data Classification and Handling Standard*. Because published figures are subject to disclosure controls, changes to methodology go to the Disclosure Committee.

## Support and change

Releases follow the vendor's schedule. Methodology changes are approved by the Head of Sustainability, with review by Financial Reporting. Support requests go through Deckhand.

## Resilience

Greenwater relies on the vendor's recovery arrangements, reviewed annually. As a tier 4 system it has no separate disaster recovery plan; the main exposure is a delay to the reporting calendar, which the Sustainability team manages directly.
