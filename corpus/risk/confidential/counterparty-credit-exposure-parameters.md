---
title: "Counterparty Credit Exposure and SA-CCR: Parameter Schedule"
id: counterparty-credit-exposure-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Wholesale Credit Risk"
version: "3.3"
effective: 2026-06-01
review: 2027-06-01
summary: "Current internal collateral haircuts, wrong-way risk triggers and multiplier, limit early warning and CVA pricing recovery assumption for counterparty credit exposure."
systems: [meridian-risk, collateral-mgmt]
refers_to: [counterparty-credit-exposure]
related: [counterparty-credit-exposure, wholesale-credit-policy-limits-schedule, market-risk-policy-limits-schedule, sop-counterparty-limit-monitoring]
---

# Counterparty Credit Exposure and SA-CCR: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Counterparty Credit Exposure and SA-CCR* methodology. It is confidential because the haircuts and wrong-way risk triggers show how the bank limits and prices counterparty exposure. PFE limits by counterparty rating are held in the *Wholesale Credit Policy: Limits and Delegated Authorities Schedule* and are not repeated here. The SA-CCR supervisory factors and the alpha of 1.4 are set by OSFI and are not Juniper Bay parameters.

## Internal collateral haircuts

Haircuts apply to the market value of collateral received for limit and exposure monitoring. Market Risk reviews them every quarter.

| Collateral | Haircut | Previous |
|---|---|---|
| Cash in CAD | 0% | 0% |
| Government of Canada bonds, up to 1 year | 0.6% | 0.8% |
| Government of Canada bonds, 1 to 5 years | 1.6% | 1.8% |
| Government of Canada bonds, over 5 years | 3.4% | 3.4% |
| Provincial and agency bonds | 4.2% | 4.5% |
| Investment-grade corporate bonds | 7.5% | 8.0% |
| Main-index equities | 15% | 15% |

An extra haircut of 8% applies when the collateral currency differs from the exposure currency.

## Other parameters

| Parameter | Current value | Previous value | Approved by |
|---|---|---|---|
| General wrong-way risk trigger: correlation of exposure with counterparty credit spread | Above 0.45 | Above 0.50 | Senior Credit Committee |
| Multiplier on PFE for flagged counterparties | 1.30 | 1.20 | Senior Credit Committee |
| Counterparty limit early warning | 82% of limit | 85% | Senior Credit Committee |
| Disputed margin call escalation | 3 business days | 5 business days | Enterprise Risk Committee |
| LGD for pricing CVA on unrated counterparties | 62% | 60% | Enterprise Risk Committee |

The correlation is measured over 90 days of daily changes in the counterparty's credit spread, or in a sector index where no spread exists. Collateral issued by the counterparty or a related party receives no credit whatever the correlation.

## Rationale

The multiplier rose to 1.30 after two back-tests showed that flagged counterparties' exposures moved more than the simulation predicted in stressed spreads. The early warning moved from 85% to 82% so that Wholesale Credit Risk has time to act before the amber utilization of the *Risk Appetite Framework: Limits and Delegated Authorities Schedule* is reached. The shorter dispute window follows two cases where a dispute stayed open for a week.

## Review triggers

The Head of Wholesale Credit Risk reopens the schedule when the PFE back-test falls outside its confidence band for two consecutive quarters, when Margin Call reports more than a set number of disputes in a month, or when OSFI changes the CVA approach. Haircuts are reviewed each quarter with Market Risk.

## Worked example

Current values. A counterparty rated in reporting grades 4 to 6 has a PFE limit of CAD 880 million in the wholesale limits schedule and a simulated 97.5% PFE of CAD 640 million.

1. Utilization before any flag is 640 / 880 = 72.7%, below the 82% early warning (CAD 721.6 million).
2. The 90-day correlation of exposure with the counterparty's credit spread is 0.52, above 0.45, so the counterparty is flagged and PFE is multiplied by 1.30: 640 × 1.30 = CAD 832 million.
3. Utilization becomes 832 / 880 = 94.5%. This is above the early warning, so Wholesale Credit Risk escalates under *Counterparty Limit Monitoring*.
4. The counterparty has posted CAD 10 million of Government of Canada bonds with 3 years to maturity. After the 1.6% haircut, the collateral is worth 10 × (1 − 0.016) = CAD 9.84 million.
