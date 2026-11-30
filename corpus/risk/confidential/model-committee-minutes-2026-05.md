---
title: "Model Risk Committee: Minutes, 2026-05"
id: model-committee-minutes-2026-05
division: risk
classification: confidential:risk
doc_type: minutes
owner: "Head of Model Risk Management"
version: "1.0"
effective: 2026-05-20
summary: "Minutes of the Model Risk Committee meeting of 20 May 2026: RiskRate drift, AI model intake, inventory growth and actions."
systems: [model-inventory, riskrate, meridian-risk, beacon]
policies: [model-risk-policy, ai-use-policy]
refers_to: [model-committee-minutes-2026-01, model-risk-policy-limits-schedule]
related: [model-committee-minutes-2026-01, model-committee-minutes-2026-09, riskrate-system-overview, model-risk-e-23-uplift-charter]
---

# Model Risk Committee: Minutes, 2026-05

**Date:** 20 May 2026. **Chair:** Head of Model Risk Management.

## Attendance

The Head of Model Risk Management (chair), the Chief Risk Officer, the Chief Data and Analytics Officer, the Heads of Retail Credit Risk, Wholesale Credit Risk and Market Risk, the Head of Fraud Operations (item 3), the Model Validation Lead and observers from Internal Audit. Quorum was met.

## 1. Inventory

The Model Registry held 1,611 models, 191 of them Tier 1. The Committee noted that new entries now include a mandatory AI flag and that the AI and machine learning count had reached 168.

## 2. RiskRate commercial real estate drift

The Head of Wholesale Credit Risk presented monitoring results showing the RiskRate commercial real estate rating model overstated credit quality for older office assets relative to realized outcomes. The Committee reviewed an interim overlay of one notch applied by the Senior Credit Committee and agreed a recalibration timeline.

**Decision:** Recalibration will be submitted for validation by 2026-09-30; the overlay stays in force until a recalibrated model is approved.

## 3. AI model intake

The Head of Fraud Operations and the Model Validation Lead discussed the Beacon fraud model update, which introduced a new machine learning component. The Committee agreed that vendor-supplied machine learning components in Beacon would be validated under the same tiering as in-house models, using vendor documentation plus independent back-testing.

**Decision:** The Beacon machine learning component is classified Tier 1 and must be validated before the next major rules release.

## 4. Validation capacity

Seven permanent validator roles were still open and contractors have been engaged. Average Tier 1 validation time remained above the target in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*.

## 5. Information items

- Meridian's VaR backtesting exceptions were within the expected range.
- A reduced-scope validation approach for Tier 3 models was approved for pilot.

## Actions

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Submit the recalibrated RiskRate model for validation | Head of Wholesale Credit Risk | 2026-09-30 |
| 2 | Validation plan for the Beacon machine learning component | Model Validation Lead | 2026-07-31 |
| 3 | Pilot the reduced-scope Tier 3 validation approach | Head of Model Risk Management | 2026-08-31 |

The meeting closed at 11:45.
