---
title: "Fraud Model Refresh: Steering Committee Status Report"
id: fraud-model-refresh-status-report
division: payments
classification: "confidential:payments"
doc_type: programme-status
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-09-30
summary: "September 2026 steering-committee status report for Fraud Model Refresh: budget, RAG, milestones, validation findings, risks and decisions."
systems: [beacon, estuary, current, switchyard, tributary]
related: [fraud-model-refresh-charter, fraud-mgmt-policy-limits-schedule, payments-strategy-fy2027, payments-quarterly-review-fy2026-q3]
---

# Fraud Model Refresh: Steering Committee Status Report

## Overall status

Overall status is **amber**, down from green in June. Schedule and quality are amber because model validation raised findings. Cost is amber. The programme replaces the rules-heavy fraud scoring in Beacon with a new model family for wires, Real-Time Rail and card authorizations, as set out in *Fraud Model Refresh: Programme Charter*.

## Budget

| Item | CAD million |
|---|---|
| Approved programme budget | 19.4 |
| Spent to 30 September 2026 | 12.1 |
| Forecast at completion | 20.1 |
| Forecast overrun | 0.7 |

The remaining spend is funded by CAD 7.1 million in the FY2027 capital plan plus CAD 0.9 million carried over from FY2026. The overrun is explained by additional data engineering for card authorization features and a longer validation cycle.

## Milestones

| Milestone | Date | Status |
|---|---|---|
| Training data built in Tributary | March 2026 | Complete |
| Wire and Real-Time Rail champion model trained in Estuary | June 2026 | Complete |
| Independent validation | October 2026 | Amber, findings open |
| Production go-live for wires and Real-Time Rail | January 2027 | Amber |
| Card authorization model go-live | April 2027 | On track |

## Validation findings

Model Risk Management raised five findings, two of them high: insufficient back-testing on first-time beneficiary wires, and unclear treatment of newly onboarded clients. The team's response plan closes all five findings by 31 October 2026. The wire false-positive rate in the pilot was 12.8 percent, against the 20 percent or less target.

## Risks

1. A go-live slip beyond January 2027 extends the period of high wire review volumes and manual workload.
2. Real-Time Rail scam losses may rise before the new model is in place.
3. Model monitoring needs the population stability triggers in *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule* configured before go-live.

## Issues

- Two senior data scientists left in August; backfills start in November.
- A feature feed from Portside was delayed by a release freeze.

## Decisions needed

1. Approve the forecast increase of CAD 0.7 million.
2. Agree that go-live proceeds only if all high findings are closed and the Fraud Rules Committee approves the initial thresholds.
