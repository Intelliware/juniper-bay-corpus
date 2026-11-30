---
title: "Meridian System Overview"
id: meridian-risk-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "2.3"
effective: 2026-05-11
review: 2027-05-11
summary: "What Meridian, the enterprise market and counterparty risk engine, does, how it is built and what it connects to."
systems: [meridian-risk, crestline, equities-oms, ledgerline, tributary, private-cloud]
policies: [market-risk-policy, model-risk-policy, bcm-standard, change-mgmt-standard]
refers_to: [meridian-risk-recovery-plan]
related: [meridian-risk-runbook, crestline-system-overview, tributary-system-overview, capital-calc-system-overview, model-inventory-system-overview]
---

# Meridian System Overview

## Purpose

Meridian is the risk engine for Juniper Bay's trading and counterparty exposures. It calculates value-at-risk and stressed value-at-risk, the standardised and internal-model capital measures under the Fundamental Review of the Trading Book, credit valuation adjustment (CVA) and potential future exposure for counterparties. Market Risk uses it every day to measure positions against limits in the *Market Risk Policy* and the *Trading Book Limits and Delegation Policy*. Results flow to Finance, Treasury and regulatory reporting.

It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Business owner |
| Head of Market Risk | Methodology owner and primary user |
| Head of Data and Analytics (including AI) | Technology owner |
| Head of Model Risk Management | Independent validation of the models in the engine |

## Architecture and hosting

Meridian is built in-house and runs on the **Drydock** private cloud. A position loader takes positions from trading platforms; a scenario service builds historical and stress scenarios from market data held in **Tributary**; a compute grid values the portfolios under each scenario; and a results store holds outputs by desk, book, risk factor and counterparty. A reporting layer serves Market Risk dashboards and the files that go to Ledgerline and Plimsoll. The models are listed in the Model Registry (Plumb Line) and validated under the *Model Risk Management Policy*.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crestline | In | Derivative positions and sensitivities |
| Spinnaker | In | Equity positions and exposures |
| Tributary | Both | Historical market data in; results out for analytics |
| Ledgerline | Out | Market risk and CVA results for reporting |
| Plimsoll | Out | Market risk RWA inputs for the capital calculation |
| Margin Call | In | Collateral held, for counterparty exposure |

## Users

Market Risk analysts, Counterparty Credit Risk, desk heads (limit views), Finance product control, Treasury and Model Risk Management.

## Data

Meridian holds positions and counterparty exposures, and its outputs feed regulatory returns. Limit values and backtesting results are held outside this document, in the Market Risk limit schedule.

## Support and change

Changes to model parameters or methodology go through the Model Risk Committee as well as the Change Advisory Board; infrastructure and code changes follow the *Technology Change Management Standard*. Routine operation is in the *Meridian Operations Runbook*.

## Resilience

Recovery objectives and test results are in the confidential *Meridian Disaster Recovery and Resilience Plan*.
