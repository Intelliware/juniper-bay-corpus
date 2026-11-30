---
title: "Macroeconomic Scenario Generation"
id: sop-macro-scenario-generation
division: risk
classification: internal
doc_type: sop
owner: "Head of Enterprise Risk and Risk Appetite"
version: "2.3"
effective: 2026-05-04
review: 2027-05-04
summary: "How Enterprise Risk builds, challenges and approves the macroeconomic scenarios and weights used for credit loss provisioning and stress testing."
systems: [meridian-risk]
policies: [stress-testing-policy, model-risk-policy]
committees: [erc]
refers_to: [ifrs9-expected-credit-loss, ifrs9-expected-credit-loss-parameters, enterprise-stress-testing, enterprise-stress-testing-parameters]
related: [sop-quarterly-ecl-run, stress-testing-policy, risk-enterprise-risk-and-risk-appetite-procedure, erc-terms-of-reference]
---

# Macroeconomic Scenario Generation

## Purpose

This procedure describes how Enterprise Risk produces one coherent set of macroeconomic scenarios that feeds both the IFRS 9 allowance and enterprise stress testing, so the bank does not tell two different economic stories to its regulators and its auditors.

## Scope

Covers the base case, the upside, one or more downside paths and the severe scenario, over the horizons required by the allowance run and the annual stress test. It does not cover reverse stress tests or climate scenarios, which have their own procedures.

## Roles

| Role | Responsibility |
|---|---|
| Economics team lead | Provides the baseline forecast and the narrative for each alternative |
| Scenario analyst (Enterprise Risk) | Translates the narratives into variable paths in Meridian |
| Challenge reviewer (Credit Risk) | Tests plausibility and internal consistency |
| Model Risk Management | Confirms the satellite models are used within their validated range |
| Head of Enterprise Risk and Risk Appetite | Recommends scenarios and weights |
| Enterprise Risk Committee | Approves scenarios and weights |

## Trigger and frequency

Each fiscal quarter, about three weeks before quarter end so that the allowance run can start on time. An unscheduled refresh is triggered when the Economics team lead reports a shock the current scenarios do not reflect, such as a sudden move in oil prices or policy rates.

## Procedure

1. The Economics team lead delivers the baseline forecast for the key variables: gross domestic product, unemployment, policy and mortgage rates, house prices, equity indices, commodity prices and the exchange rate.
2. The scenario analyst loads the baseline into Meridian and records the source, vintage and any adjustment made by Economics.
3. The Economics team lead writes a short narrative for each alternative scenario, naming the shock, its trigger and how long it lasts.
4. The scenario analyst derives the paths for each alternative using the approved projection method and checks them against historical recession and recovery episodes.
5. The challenge reviewer tests consistency: unemployment must move with output, house prices with rates, and the paths must reach the stated peak and trough at a believable pace. Differences are logged as challenge items in Meridian.
6. Economics and the scenario analyst resolve each challenge item or record why it was not accepted.
7. The scenario analyst proposes weights for each scenario, together with the weighted-average outcome and its comparison with the baseline.
8. The Head of Enterprise Risk and Risk Appetite reviews the pack and any dissent, then presents it to the Enterprise Risk Committee.
9. The Enterprise Risk Committee approves the scenarios and weights, or requires changes. The approval is recorded in the minutes and in Meridian.
10. The scenario analyst publishes the approved set as read-only and notifies the ECL run owner and the stress testing team. Weight values for the allowance sit in the parameter schedules named below.

## Controls

- Version-locked scenario set in Meridian after approval.
- Independent challenge by someone outside the Economics team.
- Weights changed only by committee decision.
- Reconciliation of the weighted outcome to the baseline reviewed each quarter.

## Exceptions and escalation

If Economics cannot supply a baseline by the due date, the previous baseline is rolled forward with an explicit adjustment, approved by the Head of Enterprise Risk and Risk Appetite and reported to the Chief Risk Officer. A challenge item that stays open at committee date is presented with the reviewer's view.

## Records

Forecast inputs, challenge log, committee papers and the locked scenario set are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Scenario set approved at least ten working days before the allowance run; number of open challenge items at committee; count of out-of-cycle refreshes in the year.

## Related documents

*IFRS 9 Expected Credit Loss Calculation: Parameter Schedule*; *Enterprise Stress Testing and Capital Projection: Parameter Schedule*; *Enterprise Stress Testing Policy*; *Quarterly Expected Credit Loss Run and Overlay Approval*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-11-03 | Added consistency checks between variables | Chief Risk Officer |
| 2.3 | 2026-05-04 | Joint use for stress testing | Head of Enterprise Risk and Risk Appetite |
