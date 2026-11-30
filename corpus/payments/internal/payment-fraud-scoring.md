---
title: "Payment Fraud Scoring and Decisioning"
id: payment-fraud-scoring
division: payments
classification: internal
doc_type: calculation-methodology
owner: "Head of Fraud Operations"
version: "3.0"
effective: 2026-07-01
review: 2027-07-01
summary: "How Beacon turns a fraud model probability and a set of rules into a 0 to 100 score, how the score maps to approve, step-up, hold or decline, and how detection and false-positive measures are calculated."
systems: [beacon, switchyard, current]
policies: [fraud-mgmt-policy, model-risk-policy]
refers_to: [payment-fraud-scoring-parameters, fraud-mgmt-policy-limits-schedule]
related: [payment-fraud-scoring-parameters, fraud-mgmt-policy, fraud-model-refresh-charter, payments-fraud-operations-overview, beacon-system-overview]
---

# Payment Fraud Scoring and Decisioning

## Purpose and scope

This methodology describes how Beacon scores each outgoing payment and card authorization and what happens as a result. It covers wires, email money transfers, Real-Time Rail payments, EFT originations and card authorizations through Switchyard. It is used by Fraud Operations to tune and monitor decisions, by Model Risk Management to validate the model, and by Payments Operations to understand why a payment was held. The numeric thresholds are confidential and sit in a separate schedule. The loss and reimbursement limits are in the *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Formula

A payment receives a model score, then rule points, and the total decides the action for its channel.

```text
Step 1  Calibrated probability p from the model (0 < p < 1)
Step 2  Odds = p / (1 - p)
        Reference odds = K x Base odds
        Base odds = base fraud rate / (1 - base fraud rate), per channel
Step 3  Model score = 50 + 10 x log2( Odds / Reference odds ), limited to 0..100, rounded
Step 4  Final score = MIN(100, Model score + SUM of rule points that fire)
Step 5  Action = band of the Final score for the channel:
        approve | step-up | hold | decline   (wires: release, release and sample, hold)
Step 6  Hard rules override Step 5: a sanctions hit or a confirmed mule beneficiary
        blocks the payment whatever the score.

Alert rate           = Alerts / Payments scored
Alert-to-fraud ratio = Alerts / Confirmed fraud alerts
False-positive ratio = False alerts / Confirmed fraud alerts
False-positive rate  = Held payments released as genuine / Payments held
Value detection rate = Fraud value stopped / (Fraud value stopped + Fraud value lost)
Fraud loss (bp)      = Fraud value lost / Payment value x 10,000
```

Each 10 points on the score doubles the odds of fraud, and a score of 50 means the payment carries K times the channel's average fraud odds.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| p | Calibrated fraud probability for the payment | 0 to 1 | Beacon model |
| Base fraud rate | Share of payments in the channel that are confirmed fraud over the last 12 months | Ratio | Beacon case data |
| K | Multiple of base odds that maps to a score of 50 | Number | Model Risk Management sign-off |
| Rule points | Points added by a rule such as new payee or unusual device | Points | Beacon rule library |
| Alerts | Payments that received a step-up, hold or decline | Count | Beacon |
| Confirmed fraud | Alerts later confirmed as fraud by an investigator or the client | Count | Beacon cases |

## Conventions

- **Scale:** scores are whole numbers from 0 to 100 and are compared with band limits inclusively, so a score equal to the lower limit of a band falls in that band.
- **Order of rules:** hard rules are applied first, then scored rules, then the band lookup. Rule points cannot lower a score.
- **Channels are scored separately.** The base fraud rate and the bands differ for wires, email money transfers, Real-Time Rail, EFT and cards because loss patterns and customer tolerance differ.
- **Real-time budget:** Beacon returns a decision to Current or Switchyard inside the channel's time budget. If Beacon does not answer in time, the channel's fail-safe rule applies: card authorizations fall back to the issuer limits, and wires are held.
- **Step-up** means a one-time passcode or push confirmation; failure of the step-up escalates the payment to hold.
- **Measurement window:** monthly measures use the payment date and are restated at day 60 once late-reported fraud has arrived.
- **Value** is measured in CAD at the transaction date; foreign currency payments use the mid rate in *Foreign Exchange Conversion Rate and Markup*.

## Worked example

Illustrative values, not current parameters. A Real-Time Rail payment has a calibrated probability of 1.12% (p = 0.0112), the channel's base fraud rate is 0.03% and K is 20.

1. Odds = 0.0112 / 0.9888 = 0.011327.
2. Base odds = 0.0003 / 0.9997 = 0.00030009, so Reference odds = 20 x 0.00030009 = 0.0060018.
3. Model score = 50 + 10 x log2(0.011327 / 0.0060018) = 50 + 10 x 0.9164 = 59.16, which rounds to 59.
4. Two rules fire: new payee within 24 hours (illustrative +12 points) and an amount well above the client's usual payments (+6 points). Final score = 59 + 12 + 6 = 77.
5. With illustrative bands of 0 to 44 approve, 45 to 69 step-up, 70 to 89 hold and 90 to 100 decline, the payment is held for analyst review.

Monthly measures for a channel with 1,200,000 payments scored, 3,600 alerts and 410 confirmed fraud alerts: alert rate = 0.30%, alert-to-fraud ratio = 8.78 to 1, false-positive ratio = 3,190 / 410 = 7.78 to 1. If CAD 2.3 million of fraud was stopped and CAD 0.7 million was lost on CAD 2,000 million of payments, the value detection rate is 2.3 / 3.0 = 76.7% and fraud loss is 3.5 basis points.

## Parameters

The calibrated parameters are the band limits for each channel, the rule points, the step-up and hold rules (new payee age, amount and velocity multiples), the decision-time targets for held payments and the monitoring targets. Current values are in the *Payment Fraud Scoring and Decisioning: Parameter Schedule*. The wire hold threshold and the two-approver review for large wires are described in the schedule and the Fraud Operations procedures.

## Controls and governance

The Head of Fraud Operations owns the method and the rule library. Model changes are validated by Model Risk Management under the Model Risk Management Policy before they reach production, with monitoring of population stability and drift each month. Rule and threshold changes go through the Fraud Rules Committee and, for thresholds, the approval of the Chief Risk Officer. Fraud Operations back-tests the bands each quarter against confirmed fraud, and Internal Audit tests the decision log. Every decision records the model version, the rules that fired and the final score so an analyst or an auditor can reproduce it.

## Regulatory basis

The method supports the fraud-prevention expectations in OSFI's operational risk and technology guidelines and the Financial Consumer Protection Framework's rules on reimbursing and communicating with clients. Large fraud-related transfers are also screened under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act, and suspicious activity found by this process is passed to Compliance for reporting.

## Related documents

*Fraud Risk Management Policy*, *Fraud Model Refresh: Programme Charter*, *Fraud Operations: Unit Overview*, *Beacon System Overview*, *Switchyard System Overview*.
