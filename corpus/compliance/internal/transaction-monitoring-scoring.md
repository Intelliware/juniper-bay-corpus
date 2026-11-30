---
title: "Transaction Monitoring Scenarios and Alert Scoring"
id: transaction-monitoring-scoring
division: compliance
classification: internal
doc_type: calculation-methodology
owner: "Chief Anti-Money Laundering Officer"
version: "3.4"
effective: 2026-06-01
review: 2027-06-01
summary: "How Undertow scenarios detect unusual activity, how alerts are scored and prioritized, and how thresholds are tuned with above-the-line and below-the-line testing."
systems: [undertow, tributary]
policies: [aml-atf-policy]
refers_to: [transaction-monitoring-scoring-parameters]
related: [sop-tm-threshold-tuning, aml-atf-policy-limits-schedule, aml-customer-risk-rating, sop-unusual-activity-investigation, undertow-system-overview]
---

# Transaction Monitoring Scenarios and Alert Scoring

## Purpose and scope

This methodology explains how Undertow turns transactions into scored alerts for the Financial Intelligence Unit, and how the thresholds behind each scenario are tuned. It covers deposits, withdrawals, transfers, wires and card activity across Juniper Bay Bank, Wealth and Payments, using transactions from Tributary. Analysts use the score to decide which alerts to open first, the Chief Anti-Money Laundering Officer uses the productivity measures to show that monitoring is effective, and the AML/ATF Oversight Committee approves changes. Alert handling steps are in *Unusual Activity Investigation and STR Filing*.

## Formula

```text
Step 1  Scenario trigger:    a scenario fires when its measure reaches its threshold:  r = observed measure / threshold  ≥ 1
Step 2  Severity:            S = severity multiplier from the band of r   (the further above threshold, the higher)
Step 3  Scenario points:     P_s = B_s × S_s                   (B_s = base score of scenario s)
Step 4  Alert score:         Score = min( 100 ; ( Σ P_s ) × ( 1 + U ) + N )
                               U = uplift for the client's risk rating (the larger of the risk-rating and PEP uplifts)
                               N = network uplift when the client is linked to a subject of a suspicious transaction report
Step 5  Priority:            band of Score: auto-close with sampling, Level 1 review, or Level 2 review and case
Step 6  Productivity:        Alert-to-case rate = cases opened / alerts;   Case-to-STR rate = suspicious transaction reports filed / cases
```

The scenario library includes structuring of cash deposits, rapid movement of funds, international wire velocity, exposure to higher-risk jurisdictions and dormant account reactivation, with more for card and account-takeover patterns.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Measure | Value measured by the scenario (cash total, share of credits moved, wire count) | CAD, percentage or count | Undertow |
| Threshold | The level at which the scenario fires | Same as the measure | Scenario schedule |
| B_s | Base score for scenario s | Points | Methodology schedule |
| S_s | Severity multiplier | Decimal | Methodology schedule |
| U, N | Client-rating and network uplifts | Percentage, points | Methodology schedule |

## Conventions

- Scenarios run daily after the end-of-day load, with some real-time scenarios on wires and cards. Alerts raised the same day on the same client are merged into one alert that carries every scenario.
- Business days follow the Canadian banking calendar. Time windows such as 48 hours run on the transaction timestamp.
- Amounts are in CAD. Foreign currency transactions are converted at the Bank of Canada rate for the previous business day.
- The score is rounded to one decimal. The client risk rating is the one in Mariner KYC on the alert date.
- Thresholds are tuned scenario by scenario, never several at once, and every change is tested before release.
- An alert is closed, escalated or converted into a case. Alerts never wait for a fixed number of days before a decision; the decision on a suspicious transaction report is made as soon as practicable after reasonable grounds to suspect are established, and the internal decision-time target is in the schedule.

## Worked example

Illustrative values, not current parameters.

A high-risk client triggers two scenarios. Structuring has an illustrative threshold of CAD 7,800 over five business days and the client deposited CAD 17,160, so r = 2.2 and the illustrative severity is 1.5. Rapid movement has a threshold of 80% in 48 hours and the client moved 96%, so r = 1.2 and severity is 1.0. Illustrative base scores are 30 and 24.

1. P = 30 × 1.5 + 24 × 1.0 = 45 + 24 = 69.
2. With a client-rating uplift of 20%, 69 × 1.2 = 82.8.
3. The client is linked to a prior suspicious transaction report subject, adding a network uplift of 10: Score = 92.8.
4. With illustrative bands below 40 auto-close, 40 to 69 Level 1 and 70 or above Level 2, the alert goes to Level 2 review.

Tuning illustration. The structuring threshold produces 4,200 alerts in twelve months, of which 546 become cases: an alert-to-case rate of 13.0%. Lowering the threshold to 80% of its value adds 1,600 alerts and 80 cases: a marginal yield of 5.0%, and an overall rate of 10.8%. A below-the-line sample of 1,000 unalerted cases finds 4 that merit a case, 0.4%. The marginal yield of 5.0% is well above the 0.4% found below the line, so lowering the threshold would find more activity at a cost of 1,600 more alerts a year. The decision belongs to the approvers named in the limits schedule, who also weigh analyst capacity.

## Parameters

The calibrated parameters are the base scores and severity bands, the client-rating and network uplifts, the alert score bands, the sampling rate for auto-closed alerts, the internal decision-time target and the productivity ranges. Current values are in the *Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule*. The scenario thresholds themselves, and the below-the-line sampling rate for transactions that did not alert, are in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Chief Anti-Money Laundering Officer owns the method. The AML/ATF Oversight Committee approves any threshold change under the authority table in the limits schedule, and the change follows *Transaction Monitoring Threshold Tuning*. Model Risk Management validates scoring each year. The Financial Intelligence Unit reconciles Tributary transaction counts to Undertow input each day, and a failed load is escalated before alerts are closed for the day. Independent testing covers data completeness, scenario logic and tuning evidence as part of the two-year effectiveness review.

## Regulatory basis

The Proceeds of Crime (Money Laundering) and Terrorist Financing Act requires ongoing monitoring of business relationships and the reporting of suspicious transactions as soon as practicable once reasonable grounds to suspect exist. FINTRAC guidance covers monitoring, risk-based approaches and the quality of reports. This document is not legal or regulatory guidance.

## Related documents

*Unusual Activity Investigation and STR Filing*, *Transaction Monitoring Threshold Tuning*, *AML Client Risk Rating*, *Undertow System Overview*.
