---
title: "Next-Best-Action Scoring: Parameter Schedule (superseded)"
id: next-best-action-scoring-parameters-v1
division: digital
classification: confidential:digital
doc_type: parameter-schedule
owner: "Head of Personalization and Digital Marketing"
version: "1.5"
effective: 2025-12-15
review: 2026-06-15
summary: "Superseded version of the Next-Best-Action Scoring: Parameter Schedule, in force from 2025-12-15 until 2026-06-15."
systems: [wavelength, estuary]
policies: [model-risk-policy, fair-treatment]
refers_to: [next-best-action-scoring-parameters, next-best-action-scoring, fair-treatment]
related: [next-best-action-scoring-parameters, next-best-action-scoring, digital-strategy-fy2027, model-risk-policy-limits-schedule]
superseded_by: next-best-action-scoring-parameters
---

# Next-Best-Action Scoring: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-12-15 until 2026-06-15. It was replaced by the *Next-Best-Action Scoring: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-06-15. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose and status

This schedule held the calibrated values named in *Next-Best-Action Scoring*. It is confidential to Digital Banking. The Digital Product Council approves caps and thresholds on the recommendation of the Head of Personalization and Digital Marketing, with Compliance consulted on suppression rules. Wavelength holds the configuration, and each change is tested in a control group before release. Fraud alerts, credit decisions and regulatory notices are outside these caps.

## Parameter values

| Parameter | Value | Effective | Approving body |
|---|---|---|---|
| Overall marketing contact cap | 5 marketing contacts per client in a rolling 7 days | 2025-12-15 | Digital Product Council |
| Push notification cap | 3 per client in a rolling 7 days | 2025-12-15 | Digital Product Council |
| Email cap | 3 per client in a rolling 7 days | 2025-12-15 | Digital Product Council |
| In-app placement cap | 6 impressions per client in a rolling 7 days | 2025-12-15 | Head of Personalization and Digital Marketing |
| Minimum propensity, in-app | 0.030 | 2025-12-15 | Head of Personalization and Digital Marketing |
| Minimum propensity, push | 0.050 | 2025-12-15 | Head of Personalization and Digital Marketing |
| Minimum propensity, email | 0.042 | 2025-12-15 | Head of Personalization and Digital Marketing |
| Minimum propensity, contact centre prompt | 0.065 | 2025-12-15 | Head of Personalization and Digital Marketing |
| Minimum expected value | CAD 3.50 | 2025-12-15 | Digital Product Council |
| Control group size | 3.0% of eligible clients per action | 2025-12-15 | Head of Personalization and Digital Marketing |
| Cooling-off after a declined offer | 21 days | 2025-12-15 | Head of Personalization and Digital Marketing |
| Cooling-off after 3 ignored impressions | 10 days | 2025-12-15 | Head of Personalization and Digital Marketing |
| Suppression after a complaint on the topic | 60 days | 2025-12-15 | Chief Compliance Officer |
| Suppression after the end of a hardship arrangement | 45 days | 2025-12-15 | Chief Compliance Officer |
| Quiet hours for push and email | 22:00 to 08:00 | 2025-12-15 | Head of Personalization and Digital Marketing |

Clients with a vulnerability flag receive no sales offers while the flag is active, and the rule has no time limit.

## Review triggers

The Head of Personalization and Digital Marketing reviews the schedule each quarter, and the Digital Product Council each year. A parameter is reviewed sooner when:

- The unsubscribe or push opt-out rate for a channel rises by more than 20% over its trailing three-month average.
- Uplift in a control group for a major action falls below 0.5 percentage points for two months.
- A complaint or Compliance finding is linked to message frequency or content.
- Model Risk Management reports drift in a propensity model.
