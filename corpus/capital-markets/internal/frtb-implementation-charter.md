---
title: "FRTB Implementation: Programme Charter"
id: frtb-implementation-charter
division: capital-markets
classification: internal
doc_type: programme-charter
owner: "Group Head, Capital Markets"
version: "1.0"
effective: 2026-03-09
review: 2027-03-09
summary: "Programme charter for FRTB Implementation: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [crestline, equities-oms, meridian-risk, capital-calc, market-data-hub, ledgerline]
policies: [market-risk-policy, model-risk-policy]
refers_to: [frtb-implementation-status-report]
related: [capital-markets-strategy-fy2027, meridian-risk-system-overview, risk-market-risk-overview, bcbs-239-compliance-mapping]
---

# FRTB Implementation: Programme Charter

## Background and problem

The new regulatory framework for market risk capital (the Fundamental Review of the Trading Book), as adopted through the OSFI Capital Adequacy Requirements (CAR) Guideline, changes how Juniper Bay measures and reports capital for its trading book. The existing calculation relies on separate risk and data feeds that cannot meet the new data, desk-level and eligibility requirements.

## Objectives

1. Calculate regulatory capital for the trading book under the new standardized approach by the effective date.
2. Apply for and prepare the internal models approach for selected desks.
3. Provide daily desk-level reporting and the data lineage required by BCBS 239.
4. Give Finance and Corporate Treasury reliable capital forecasts.

## Scope

In scope: the trading desks of Juniper Bay Securities Inc. and Juniper Bay Securities USA LLC; market risk sensitivities in Crestline and Spinnaker; the Meridian market risk engine and Plimsoll capital calculation; data feeds from Ticker; reporting with Ledgerline. Out of scope: banking book interest rate risk, credit valuation adjustment methodology outside the new framework, and whole-bank market-risk limits.

## Milestones

| Milestone | Target |
|---|---|
| Risk-factor data and eligibility analysis | Q4 FY2026 |
| Parallel run, Rates and FX | Q4 FY2026 |
| Parallel run, Credit, Equities and Commodities | Q1 FY2027 |
| Model validation by Model Risk Management | Q2 FY2027 |
| Production go-live | Q3 FY2027 |

## Governance

The Group Head, Capital Markets is the sponsor, with the Chief Risk Officer and Chief Financial Officer as co-sponsors. The steering committee meets monthly; the Capital Markets Risk Committee receives a summary. Budget and progress are reported in the programme's steering committee status report, which is confidential.

## Dependencies

Crestline (sensitivities), Spinnaker (equity positions), Meridian (calculation engine), Plimsoll (capital aggregation), Ticker (market data), Ledgerline (regulatory returns), Model Risk Management (validation under the *Model Risk Management Policy*) and Technology capacity in the private cloud.

## Risks

- Risk-factor data quality for thinly traded factors.
- Compute capacity for scenario revaluation in Meridian.
- Scarcity of quantitative modelling skills.
- Regulatory interpretation changes late in the programme.
