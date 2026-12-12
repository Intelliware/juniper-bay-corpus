---
title: "Next-Best-Action Scoring: Parameter Schedule"
id: next-best-action-scoring-parameters
division: digital
classification: confidential:digital
doc_type: parameter-schedule
owner: "Head of Personalization and Digital Marketing"
version: "1.6"
effective: 2026-06-15
review: 2027-06-15
summary: "Current contact frequency caps, minimum propensity and expected value thresholds, control group size, cooling-off and suppression periods and quiet hours for next-best-action decisions."
systems: [wavelength, estuary]
policies: [model-risk-policy, fair-treatment]
refers_to: [next-best-action-scoring, fair-treatment]
related: [next-best-action-scoring, digital-strategy-fy2027, model-risk-policy-limits-schedule, digital-business-plan-fy2027]
supersedes: [next-best-action-scoring-parameters-v1]
---

# Next-Best-Action Scoring: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values named in *Next-Best-Action Scoring*. It is confidential to Digital Banking. The Digital Product Council approves caps and thresholds on the recommendation of the Head of Personalization and Digital Marketing, with Compliance consulted on suppression rules. Wavelength holds the configuration, and each change is tested in a control group before release. Fraud alerts, credit decisions and regulatory notices are outside these caps.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Overall marketing contact cap | 4 marketing contacts per client in a rolling 7 days | 2026-06-15 | 5 | Digital Product Council | Fewer opt-outs without a fall in take-up |
| Push notification cap | 2 per client in a rolling 7 days | 2026-06-15 | 3 | Digital Product Council | Push is the most intrusive channel |
| Email cap | 2 per client in a rolling 7 days | 2026-06-15 | 3 | Digital Product Council | Unsubscribe rate rose above plan |
| In-app placement cap | 5 impressions per client in a rolling 7 days | 2026-06-15 | 6 | Head of Personalization and Digital Marketing | Impressions are low-intrusion |
| Minimum propensity, in-app | 0.035 | 2026-06-15 | 0.030 | Head of Personalization and Digital Marketing | Low-cost channel tolerates lower propensity |
| Minimum propensity, push | 0.058 | 2026-06-15 | 0.050 | Head of Personalization and Digital Marketing | Higher intrusion needs higher likelihood |
| Minimum propensity, email | 0.047 | 2026-06-15 | 0.042 | Head of Personalization and Digital Marketing | |
| Minimum propensity, contact centre prompt | 0.072 | 2026-06-15 | 0.065 | Head of Personalization and Digital Marketing | Agent time is scarce |
| Minimum expected value | CAD 4.20 | 2026-06-15 | CAD 3.50 | Digital Product Council | Excludes actions that do not cover cost to serve |
| Control group size | 4.5% of eligible clients per action | 2026-06-15 | 3.0% | Head of Personalization and Digital Marketing | Gives enough power to detect a 1 point uplift |
| Cooling-off after a declined offer | 28 days | 2026-06-15 | 21 days | Head of Personalization and Digital Marketing | |
| Cooling-off after 3 ignored impressions | 14 days | 2026-06-15 | 10 days | Head of Personalization and Digital Marketing | |
| Suppression after a complaint on the topic | 90 days from closure | 2026-06-15 | 60 days | Chief Compliance Officer | Fair treatment commitment |
| Suppression after the end of a hardship arrangement | 60 days | 2026-06-15 | 45 days | Chief Compliance Officer | Avoids selling credit to clients in recovery |
| Quiet hours for push and email | No sends between 21:15 and 08:15 local time | 2026-06-15 | 22:00 to 08:00 | Head of Personalization and Digital Marketing | |

Clients with a vulnerability flag receive no sales offers while the flag is active, and the rule has no time limit.

## Review triggers

The Head of Personalization and Digital Marketing reviews the schedule each quarter, and the Digital Product Council each year. A parameter is reviewed sooner when:

- The unsubscribe or push opt-out rate for a channel rises by more than 20% over its trailing three-month average.
- Uplift in a control group for a major action falls below 0.5 percentage points for two months.
- A complaint or Compliance finding is linked to message frequency or content.
- Model Risk Management reports drift in a propensity model.

## Worked example with current values

Use the client from the methodology: four candidate actions, one push notification already sent this week and one email, so 2 marketing contacts in the last 7 days.

1. Minimum propensity for push is 0.058. The savings goal (0.110) and insurance quote (0.080) pass; the travel card (0.034) fails, and the credit line increase is not eligible. Minimum expected value is CAD 4.20, and both EV values (26.40 and 10.80) pass.
2. The overall cap of 4 leaves 2 contacts, and the push cap of 2 leaves 1 push. The savings goal ranks first and is sent as a push, which brings the total to 3 contacts. The insurance quote (0.080) clears the email minimum of 0.047 and the email cap (1 of 2 used), and 3 is below 4, so it may follow by email on a later send, which would take the total to the cap of 4.
3. The send is held until 08:15 if the client's local time is inside the quiet hours.
4. The test group for the savings goal action keeps 4.5% of eligible clients as a control, so in a population of 400,000 eligible clients 18,000 form the control group.
