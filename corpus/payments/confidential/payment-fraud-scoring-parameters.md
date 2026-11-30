---
title: "Payment Fraud Scoring and Decisioning: Parameter Schedule"
id: payment-fraud-scoring-parameters
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Fraud Operations"
version: "3.0"
effective: 2026-07-01
review: 2027-07-01
summary: "Current score bands by channel, rule points, step-up and hold rules, decision-time targets and monitoring targets for Beacon payment fraud decisioning."
systems: [beacon, switchyard, current]
policies: [fraud-mgmt-policy, model-risk-policy]
refers_to: [payment-fraud-scoring, fraud-mgmt-policy-limits-schedule]
related: [payment-fraud-scoring, fraud-mgmt-policy-limits-schedule, payments-risk-policy-limits-schedule, payments-fraud-operations-overview]
---

# Payment Fraud Scoring and Decisioning: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values behind *Payment Fraud Scoring and Decisioning*. It is confidential to Juniper Bay Payments. The Fraud Rules Committee reviews the bands each quarter, and a change to any band needs the approval of the Head of Fraud Operations and the Chief Risk Officer. Beacon holds a copy, and Fraud Operations confirms the configuration against this schedule after each change.

## Score bands by channel

Scores run from 0 to 100. The wire bands are unchanged from the existing wire review rules: scores of 0 to 49 release, 50 to 79 release and sample for post-payment review, and 80 to 100 hold for manual review.

| Channel | Approve | Step-up | Hold | Decline |
|---|---|---|---|---|
| Wire | 0 to 49 (release) | not used | 80 to 100 (50 to 79 release and sample) | not used |
| Real-Time Rail | 0 to 39 | 40 to 64 | 65 to 84 | 85 to 100 |
| Email money transfer | 0 to 41 | 42 to 66 | 67 to 86 | 87 to 100 |
| Card authorization | 0 to 73 | 74 to 88 | not used | 89 to 100 |
| EFT origination | 0 to 54 (55 to 71 release and sample) | not used | 72 to 100 | not used |

## Other parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Rule points, new payee within 24 hours | +15 points | 2026-07-01 | +12 points | Fraud Rules Committee | New payees are the largest single predictor of scams |
| Rule points, amount above the velocity multiple | +8 points | 2026-07-01 | +8 points | Fraud Rules Committee | Unchanged |
| Velocity multiple | 3.4 times the client's 90-day average payment | 2026-07-01 | 3.0 times | Fraud Rules Committee | Reduces alerts on seasonal spenders |
| Rule points, unfamiliar device | +11 points | 2026-07-01 | +9 points | Fraud Rules Committee | Account takeover rose in FY2026 |
| Rule points, beneficiary with a mule indicator | +25 points | 2026-07-01 | +20 points | Fraud Rules Committee | Mule networks drive most real-time losses |
| Minimum action, new payee under 12 hours and amount of CAD 3,150 or more | Step-up, whatever the score | 2026-07-01 | New payee under 24 hours and CAD 5,000 | Head of Fraud Operations | Applies to Real-Time Rail and email money transfer |
| Score multiple K | 24 times the channel's base odds maps to a score of 50 | 2026-07-01 | 20 times | Model Risk Committee | Recalibrated with the refreshed model |
| Decision time for a held Real-Time Rail payment | 22 minutes | 2026-07-01 | 30 minutes | Head of Fraud Operations | The rail runs 24 hours a day |
| Decision time for a held email money transfer | 45 minutes | 2026-07-01 | 60 minutes | Head of Fraud Operations | Clients expect near-immediate delivery |
| Alert rate monitoring band | 0.18% to 0.42% of payments scored | 2026-07-01 | 0.20% to 0.50% | Fraud Rules Committee | Outside the band the bands are re-examined |
| Value detection target | At least 74.5% | 2026-07-01 | 72.0% | Payments Risk Committee | Supports the FY2027 fraud loss target |

Held wires are decided within 60 minutes of entering the queue in business hours, and the wire false-positive rate target is 20% or less; both are unchanged.

## Review triggers

Fraud Operations brings a band or rule forward for review when:

- The monthly alert rate leaves the monitoring band for two consecutive months.
- Value detection falls below the target, or the wire false-positive rate exceeds its target for a quarter.
- A new scam pattern accounts for more than 5% of confirmed fraud value in a month.
- Model Risk Management reports drift or a recalibration of the model.

## Worked example with current values

A Real-Time Rail payment has a calibrated probability of 1.12% (p = 0.0112) and the channel's base fraud rate is 0.03%.

1. Odds = 0.011327. Reference odds = 24 x 0.00030009 = 0.0072022.
2. Model score = 50 + 10 x log2(0.011327 / 0.0072022) = 50 + 6.53 = 56.53, which rounds to 57.
3. The payee was added 7 hours earlier, so the new-payee rule adds 15 points. The amount is CAD 6,800 against a 90-day average of CAD 1,700, which is 4.0 times and above the 3.4 multiple, so 8 points are added.
4. Final score = 57 + 15 + 8 = 80, which is in the 65 to 84 band. The payment is held, and an analyst must decide within 22 minutes.
