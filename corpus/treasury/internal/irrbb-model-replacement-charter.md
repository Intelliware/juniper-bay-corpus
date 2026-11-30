---
title: "IRRBB Model Replacement: Programme Charter"
id: irrbb-model-replacement-charter
division: treasury
classification: internal
doc_type: programme-charter
owner: "Group Treasurer"
version: "1.1"
effective: 2026-01-15
review: 2027-01-15
summary: "Programme charter for replacing the interest rate risk in the banking book engine and models."
systems: [keystone-alm, tributary, meridian-risk, model-inventory]
policies: [irrbb-policy, model-risk-policy]
refers_to: [irrbb-model-replacement-status-report]
related: [irrbb-policy, osfi-b12-compliance-mapping, treasury-asset-liability-management-overview, model-risk-policy, risk-liquidity-and-irrbb-oversight-overview]
---

# IRRBB Model Replacement: Programme Charter

## Problem

The current interest rate risk engine was built for a smaller balance sheet. It runs overnight batches, relies on a limited set of scenarios, has documentation gaps for its behavioural assumptions and depends on two specialists. It makes it hard to run new scenarios quickly or to give business lines timely answers.

## Objectives

1. Replace the legacy engine with a current platform integrated with Keystone and Tributary.
2. Improve measurement of economic value and earnings sensitivity, including more granular scenarios.
3. Rebuild and re-validate behavioural models for non-maturity deposits, prepayment and early redemption.
4. Meet OSFI Guideline B-12 expectations for documentation and independent challenge.
5. Retire the legacy model.

## Scope

In scope: the new calculation engine, data feeds, behavioural models, reporting for ALCO and the Risk Committee of the Board, parallel running and decommissioning. Out of scope: trading book market risk and funds transfer pricing curve construction, although the curve inputs are updated.

## Milestones

1. Target engine selection.
2. Data mapping and Tributary feeds.
3. Parallel running for six months.
4. Model validation under the *Model Risk Management Policy*.
5. Cut-over and legacy retirement in the third quarter of FY2027.

## Governance

Sponsor: Group Treasurer. Programme lead: Head of Asset-Liability Management. The steering committee includes the Head of Liquidity and IRRBB Oversight, the Head of Model Risk Management, the Chief Data and Analytics Officer's delegate and a Finance representative. Progress is reported monthly; see *IRRBB Model Replacement: Steering Committee Status Report*.

## Dependencies

Tributary data delivery, Model Risk Management validation capacity, Keystone platform upgrade, and the availability of ALM modellers.

## Risks

- Late or incomplete source data.
- Validation not complete before the planned cut-over.
- Knowledge held by few staff in the legacy model.
- Differences between old and new results that require explanation to ALCO.
