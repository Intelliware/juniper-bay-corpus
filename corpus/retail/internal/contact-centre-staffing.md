---
title: "Contact Centre Workforce Forecast and Staffing"
id: contact-centre-staffing
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Contact Centre"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "How the Contact Centre forecasts call volume by interval, converts it to the agents needed for a service level target using Erlang C, and adjusts for occupancy and shrinkage."
systems: [chorus]
refers_to: [contact-centre-staffing-parameters]
related: [sop-contact-centre-intraday-management, sop-contact-centre-quality-monitoring, retail-contact-centre-overview, retail-contact-centre-procedure, retail-quarterly-review-fy2026-q4]
---

# Contact Centre Workforce Forecast and Staffing

## Purpose and scope

This methodology describes how the Contact Centre forecasts incoming contacts for each half-hour interval, turns the forecast into the number of agents needed on the phones to meet a service level target, and then into the number of people to schedule. It covers inbound voice queues handled in Chorus. Workforce planners, queue managers, the Head of Contact Centre and Finance rely on it. The definitions of service level, average handle time and first contact resolution in this document are the definitions used in all contact centre reports.

## Formula

```text
Step 1  Daily volume forecast     V_day = Base × Seasonality × (1 + Trend)
Step 2  Interval forecast         Calls_i = V_day × Share_i
Step 3  Traffic (Erlangs)         A = Calls_i × AHT / Interval length in seconds
Step 4  Erlang C                  C(N, A) = [A^N / N! × N / (N − A)] / [ sum for k = 0 to N−1 of A^k / k!  +  A^N / N! × N / (N − A) ]
Step 5  Service level             SL(N) = 1 − C(N, A) × exp( −(N − A) × T / AHT )
Step 6  Agents on the phones      N = smallest whole number with SL(N) ≥ target, and A / N ≤ occupancy cap
Step 7  Agents to schedule        S = N / (1 − Shrinkage), rounded up
Step 8  Average speed of answer   ASA = C(N, A) × AHT / (N − A)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Base | Average calls for the same weekday over the last eight weeks | calls | Chorus |
| Seasonality, Trend | Index for the time of year and the recent trend in volume | ratio | workforce planning |
| Share_i | Share of the day's calls arriving in interval i | decimal | Chorus history |
| AHT | Average handle time: talk, hold and after-call work | seconds | Chorus |
| T | Service level threshold | seconds | parameter |
| N | Agents on the phones | count | calculated |
| Shrinkage | Paid time not available for calls: breaks, training, meetings, leave | percent | parameter |

## Conventions

- **Intervals.** Forecasts and results are in 30-minute intervals, local time of the queue, with daily and monthly roll-ups.
- **Service level.** The share of calls answered within T seconds, divided by calls offered less calls abandoned before the short-abandon threshold.
- **Abandon rate.** Calls abandoned after the short-abandon threshold divided by calls offered.
- **AHT.** Talk plus hold plus after-call work, divided by calls handled.
- **First contact resolution.** The share of contacts resolved with no repeat contact on the same issue by the same client within seven days. A repeat is identified from Lighthouse case notes and call dispositions.
- **Occupancy.** Handle time divided by logged-in available time. A cap prevents staffing a queue so tightly that agents have no recovery time.
- **Shrinkage.** Non-productive paid time divided by total paid time. It applies to the agents on the phones to obtain the number to schedule.
- **Special days.** Statutory holidays, payroll days, rate announcements and outages get their own seasonality index, set by workforce planning from similar past days.
- **Rounding.** Erlangs are carried to two decimals; the number of agents is always rounded up.

## Worked example

Illustrative values, not current parameters. A general banking queue has an eight-week Tuesday average of 5,200 calls, a seasonality index of 1.06 and a trend of 1.5%. The 10:00 to 10:30 interval carries 6.8% of the day. AHT is 405 seconds. The target is 80% of calls answered in 60 seconds, the occupancy cap is 90% and shrinkage is 30%.

1. V_day = 5,200 × 1.06 × 1.015 = 5,594.7 calls.
2. Calls in the interval = 5,594.7 × 6.8% = 380.4.
3. Traffic A = 380.4 × 405 / 1,800 = 85.6 Erlangs.
4. With 91 agents the service level is 79.5%, which misses the target. With 92 agents it is 84.9%.
5. Occupancy at 92 agents is 85.6 / 92 = 93.0%, above the cap of 90%, so the cap decides: N = 85.6 / 0.90 = 95.1, rounded up to 96 agents. At 96 agents the service level is 95.9% and ASA is 7.5 seconds.
6. Agents to schedule = 96 / (1 − 0.30) = 137.1, rounded up to 138.

The example shows why the occupancy cap, not the service level, often sets the staffing for large queues.

## Parameters

The calibrated parameters are named here and valued in the *Contact Centre Workforce Forecast and Staffing: Parameter Schedule*:

- service level targets by queue;
- the shrinkage allowance;
- the occupancy cap;
- the short-abandon threshold.

## Controls and governance

The Head of Contact Centre owns the method. Workforce planning compares the forecast with actual volume daily and reports forecast accuracy by week; a forecast error beyond a set range for three consecutive weeks triggers a review of the indices. Chorus is the system of record for all measures, and the intraday team follows *Contact Centre Intraday Management* when volume departs from forecast. Call quality and first contact resolution measures are calibrated under *Call Quality Monitoring and Calibration*. Finance uses the schedule requirement for the annual headcount plan.

## Regulatory basis

There is no statutory formula for staffing. Complaint handling timelines under the *Bank Act* and the *Financial Consumer Protection Framework Regulations* and the Financial Consumer Agency of Canada's complaint handling guidance require that contact channels let clients make a complaint, and the targets in the parameter schedule take that into account. Accessibility legislation requires that service be available to clients with disabilities.

## Related documents

*Contact Centre Intraday Management*, *Call Quality Monitoring and Calibration*, *Contact Centre: Unit Overview*, *Contact Centre: Client Identity Verification and Call Authentication Procedure*.
