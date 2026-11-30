---
title: "Plimsoll System Overview"
id: capital-calc-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "2.2"
effective: 2026-05-18
review: 2027-05-18
summary: "What Plimsoll, the regulatory capital calculation engine, does, how it is built and what it connects to."
systems: [capital-calc, riskrate, meridian-risk, ledgerline, tributary, private-cloud]
policies: [capital-management-policy, model-risk-policy, bcm-standard, change-mgmt-standard]
refers_to: [capital-calc-recovery-plan]
related: [capital-calc-runbook, riskrate-system-overview, meridian-risk-system-overview, ledgerline-system-overview, tributary-system-overview]
---

# Plimsoll System Overview

## Purpose

Plimsoll calculates the group's regulatory capital: risk-weighted assets for credit, market, operational and CVA risk, the CET1, Tier 1 and total capital ratios, the leverage ratio and the TLAC measures that OSFI requires of a D-SIB. It applies the approaches that the bank is approved to use, standardised or internal-ratings-based by exposure class, and records how each result was derived so Capital Management and Regulatory Reporting can explain it. It supports the *Capital Management Policy*, the Internal Capital Adequacy Assessment Process and the Enterprise Stress Testing programme.

It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Treasurer | Business owner |
| Head of Capital Management | Methodology owner and primary user |
| Head of Regulatory Reporting (Finance) | Consumer for regulatory returns |
| Head of Data and Analytics (including AI) | Technology owner |
| Head of Model Risk Management | Validates the internal models used as inputs |

## Architecture and hosting

Plimsoll is built in-house on the **Drydock** private cloud. A data intake layer gathers exposures from **Ledgerline**, credit parameters from **RiskRate**, and market risk and CVA results from **Meridian**, all via **Tributary**. A rules engine applies the approach and risk weights by exposure class, and a results and lineage store records inputs, parameters and outputs by entity, portfolio and run. Regulatory parameters are version controlled and changed only through the Change Advisory Board. The capital results published to ALCO and the Risk Committee of the Board come from Plimsoll runs that are signed off.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| RiskRate | In | Probability of default, loss given default and exposure parameters |
| Meridian | In | Market risk and CVA capital inputs |
| Ledgerline | Both | Exposure and balance sheet data in; capital results out |
| Tributary | Both | Input datasets in; archived results and lineage out |

## Users

Capital Management, Regulatory Reporting, Financial Planning and Analysis, Enterprise Risk, Treasury and Internal Audit (read-only).

## Data

Plimsoll holds exposure-level and capital data. Capital ratio targets and buffers are not stated here; they are in the confidential capital management documents owned by Corporate Treasury.

## Support and change

Regulatory changes are scheduled as projects with Capital Management acceptance. Technical changes follow the *Technology Change Management Standard*. Operation is covered in the *Plimsoll Operations Runbook*.

## Resilience

Recovery objectives and test results are in the confidential *Plimsoll Disaster Recovery and Resilience Plan*.
