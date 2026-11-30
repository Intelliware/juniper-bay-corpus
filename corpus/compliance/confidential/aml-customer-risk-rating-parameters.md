---
title: "AML Client Risk Rating: Parameter Schedule"
id: aml-customer-risk-rating-parameters
division: compliance
classification: "confidential:compliance"
doc_type: parameter-schedule
owner: "Chief Anti-Money Laundering Officer"
version: "4.1"
effective: 2026-06-01
review: 2027-06-01
summary: "Current factor weights, score bands and review cycles for AML client risk rating, with the previous values and a worked example."
systems: [kyc-hub, undertow]
refers_to: [aml-customer-risk-rating]
related: [aml-customer-risk-rating, aml-atf-policy-limits-schedule, aml-committee-minutes-2026-05, kyc-standard]
---

# AML Client Risk Rating: Parameter Schedule

## Purpose

This schedule holds the calibrated factor weights, score bands and review cycles read by Mariner KYC for the *AML Client Risk Rating* methodology. It is confidential because disclosing the weights and bands would help a client or an intermediary shape a profile to obtain a lower rating. The score that rates a client high and triggers enhanced due diligence, the authority to retain a high-risk client and the limit on deferring a periodic review are held in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule*. The AML/ATF Oversight Committee approved this schedule at its May 2026 meeting.

## Factor weights

| Factor | Current weight | Previous weight |
|---|---|---|
| Geography | 0.21 | 0.25 |
| Product and service | 0.16 | 0.17 |
| Delivery channel | 0.12 | 0.10 |
| Occupation or industry | 0.17 | 0.15 |
| Client type and structure | 0.14 | 0.13 |
| PEP and HIO status | 0.11 | 0.12 |
| Adverse media | 0.09 | 0.08 |

The weights sum to 1.00. Weights shifted toward delivery channel and adverse media after the review of cases where a client was onboarded without face-to-face verification and later filed on.

## Score bands and review cycles

| Rating | Score | Review cycle | Previous low and medium boundary |
|---|---|---|---|
| Low | Below 36 | Every 36 months | Below 32 |
| Medium | 36 to below 68 | Every 24 months | 32 to below 68 |
| High | 68 or above (as in the limits schedule) | Every 12 months | |

Additional review cycles: clients that are foreign PEPs or correspondent banking relationships are reviewed every 6 months. A trigger event leads to a re-score within 30 days of the event.

## Rationale

The low and medium boundary moved from 32 to 36 because the review of FY2026 outcomes found that clients between 32 and 36 produced no more alerts or suspicious transaction reports than the low band. The six-month cycle for foreign PEPs and correspondent relationships follows the periodic review redesign in Mariner KYC and aligns with the expectation that the highest-risk relationships get the most frequent attention.

## Review triggers

The weights and bands are reviewed every year with the enterprise risk assessment. They are reopened when the share of clients rated high moves by more than 3 percentage points in a quarter, when a below-the-line sample shows high-risk behaviour in low-rated clients, when the two-year effectiveness review identifies a design gap, or after a change in the ministerial directives.

## Worked example

Current values. A client has points geography 50, product 100, channel 50, occupation 100, client type 50, PEP and HIO 0 and adverse media 0.

1. Score = 0.21 × 50 + 0.16 × 100 + 0.12 × 50 + 0.17 × 100 + 0.14 × 50 + 0.11 × 0 + 0.09 × 0 = 10.5 + 16 + 6 + 17 + 7 = 56.5. The rating is Medium with a 24-month cycle.
2. Confirmed credible adverse media raises the adverse media points to 100: the score is 56.5 + 9.0 = 65.5, still Medium.
3. If the client also moves to non-face-to-face onboarding without strong verification, channel points rise to 100 and the score becomes 71.5, which is High. The review cycle becomes 12 months and the client needs enhanced due diligence.
