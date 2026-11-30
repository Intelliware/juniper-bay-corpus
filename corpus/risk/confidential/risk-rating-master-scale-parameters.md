---
title: "Borrower Risk Rating and PD Master Scale: Parameter Schedule"
id: risk-rating-master-scale-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Wholesale Credit Risk"
version: "3.1"
effective: 2026-03-02
review: 2027-03-02
summary: "Current PD band boundaries for the 22-notch scale, scorecard calibrations, grade mapping, LGD grades, override limits and review frequencies."
systems: [riskrate]
refers_to: [risk-rating-master-scale]
related: [risk-rating-master-scale, irb-risk-weighted-assets-parameters, wholesale-credit-policy-limits-schedule, credit-risk-policy-limits-schedule]
---

# Borrower Risk Rating and PD Master Scale: Parameter Schedule

## Purpose

This schedule holds the calibrated values for the *Borrower Risk Rating and PD Master Scale* methodology. It is confidential because the band boundaries and override limits show how the bank prices and constrains wholesale credit. RiskRate reads these values directly. The scale was recalibrated on 2026-03-02 after the annual validation; the lowest band boundary moved from 0.018% to 0.020% and the investment-grade boundary from 0.35% to 0.38%.

## PD master scale

Bands run from the lower boundary up to, but excluding, the upper one. The PD for a notch is the geometric midpoint. Notches 20, 21 and 22 are default grades with a PD of 100%.

| Notch | External equivalent | Lower | Upper | Notch PD |
|---|---|---|---|---|
| 1 | AAA | 0.020% | 0.027% | 0.023% |
| 2 | AA+ | 0.027% | 0.036% | 0.031% |
| 3 | AA | 0.036% | 0.048% | 0.042% |
| 4 | AA- | 0.048% | 0.065% | 0.056% |
| 5 | A+ | 0.065% | 0.087% | 0.075% |
| 6 | A | 0.087% | 0.117% | 0.101% |
| 7 | A- | 0.117% | 0.157% | 0.136% |
| 8 | BBB+ | 0.157% | 0.211% | 0.182% |
| 9 | BBB | 0.211% | 0.283% | 0.244% |
| 10 | BBB- | 0.283% | 0.380% | 0.328% |
| 11 | BB+ | 0.380% | 0.617% | 0.484% |
| 12 | BB | 0.617% | 1.003% | 0.787% |
| 13 | BB- | 1.003% | 1.630% | 1.279% |
| 14 | B+ | 1.630% | 2.649% | 2.078% |
| 15 | B | 2.649% | 4.304% | 3.376% |
| 16 | B- | 4.304% | 6.993% | 5.486% |
| 17 | CCC+ | 6.993% | 11.363% | 8.914% |
| 18 | CCC | 11.363% | 18.463% | 14.484% |
| 19 | CCC- | 18.463% | 30.000% | 23.535% |

## Scorecard calibration

| Scorecard | Base score | Base odds (good to bad) | Points to double the odds |
|---|---|---|---|
| Large corporate | 600 | 80:1 | 22 |
| Mid-market | 600 | 40:1 | 24 |
| Commercial real estate | 600 | 50:1 | 25 |
| Agriculture | 600 | 35:1 | 26 |
| Small business | 600 | 30:1 | 28 |

## Reporting grades

The 12-grade RiskRate reporting scale used in the *Credit Risk Policy: Limits and Delegated Authorities Schedule* and the *Wholesale Credit Policy: Limits and Delegated Authorities Schedule* groups the notches as follows.

| Grade | Notches | Grade | Notches |
|---|---|---|---|
| 1 | 1 and 2 | 7 | 11 and 12 |
| 2 | 3 and 4 | 8 | 13 and 14 |
| 3 | 5 and 6 | 9 | 15 and 16 |
| 4 | 7 and 8 | 10 | 17, 18 and 19 |
| 5 | 9 | 11 | 20 |
| 6 | 10 | 12 | 21 and 22 |

## LGD grades

| LGD grade | Expected LGD |
|---|---|
| A | Below 10% |
| B | 10% to below 20% |
| C | 20% to below 30% |
| D | 30% to below 45% |
| E | 45% to below 60% |
| F | 60% or more |

## Overrides and review

| Parameter | Current value | Previous value |
|---|---|---|
| Upward override, portfolio manager approval | Up to 1 notch | Up to 1 notch |
| Upward override, Head of Wholesale Credit Risk approval | Up to 2 notches; none beyond | Up to 3 notches |
| Override rate early warning | 8.5% of annual ratings | 10.0% |
| Override rate red trigger | 12.0% of annual ratings | 14.0% |
| Review frequency, notch 14 or stronger | Every 12 months | Every 12 months |
| Review frequency, notch 15 or weaker | Every 6 months | Every 12 months |
| Review frequency, watch list | Every 3 months | Every 3 months |

The Model Risk Committee approved the changes on 2026-02-17, with the tighter upward override limit following an audit finding on override concentration in the commercial real estate team.

## Review triggers

The Head of Wholesale Credit Risk reopens the schedule when a scorecard's Gini falls below the red level in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*, when observed default rates for two consecutive quarters fall outside the band for a notch, when the override rate crosses the early warning, or when the external agency equivalence check shows more than three notches of drift for a rated group.

## Worked example

Current values. A mid-market borrower scores 652.

1. odds = 40 × 2^((652 − 600) / 24) = 40 × 4.4898 = 179.59, so PD_raw = 1 / 180.59 = 0.5537%.
2. 0.5537% lies in the notch 11 band (0.380% to 0.617%), so BRR_model = 11 (BB+ equivalent) and the notch PD is 0.484%.
3. Notch 11 is reporting grade 7.
4. An analyst proposes an upgrade of 2 notches to notch 9. That is within the Head of Wholesale Credit Risk's limit, so it needs that approval. A proposal of 3 notches would be refused.
