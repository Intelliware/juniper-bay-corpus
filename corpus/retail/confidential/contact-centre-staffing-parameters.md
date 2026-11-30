---
title: "Contact Centre Workforce Forecast and Staffing: Parameter Schedule"
id: contact-centre-staffing-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Contact Centre"
version: "2.0"
effective: 2026-09-01
review: 2027-03-01
summary: "Current service level targets by queue, shrinkage allowance, occupancy cap and short-abandon threshold for contact centre staffing."
systems: [chorus]
refers_to: [contact-centre-staffing]
related: [sop-contact-centre-intraday-management, retail-quarterly-review-fy2026-q4, retail-business-plan-fy2027, retail-contact-centre-overview]
---

# Contact Centre Workforce Forecast and Staffing: Parameter Schedule

This schedule holds the current calibrated values for the *Contact Centre Workforce Forecast and Staffing* methodology. The average speed of answer target of 45 seconds that the Contact Centre reports against is a separate measure from the service level targets below. All figures are fictional and illustrative.

## Service level targets by queue

| Queue | Target | Effective | Previous target | Approving body |
|---|---|---|---|---|
| General banking | 80% of calls answered in 45 seconds | 2026-09-01 | 80% in 60 seconds | Head of Retail |
| Cards | 80% of calls answered in 30 seconds | 2026-09-01 | 80% in 40 seconds | Head of Retail |
| Lost and stolen cards and fraud | 90% of calls answered in 20 seconds | 2026-03-02 | 90% in 20 seconds | Head of Retail |
| Mortgages and lending | 75% of calls answered in 60 seconds | 2026-09-01 | 75% in 75 seconds | Head of Retail |
| Collections inbound | 70% of calls answered in 90 seconds | 2026-03-02 | 70% in 90 seconds | Head of Retail |

The targets were tightened in September 2026 after the average speed of answer in FY2026 Q3 slipped, and the Head of Contact Centre accepted the headcount cost in the FY2027 plan.

## Staffing parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Shrinkage allowance | 31.5% | 2026-09-01 | 30.0% | Head of Contact Centre | Higher training and leave time observed in FY2026 |
| Occupancy cap | 86.5% | 2026-09-01 | 88.0% | Head of Contact Centre | Protects quality and attrition |
| Short-abandon threshold | 8 seconds | 2026-03-02 | 5 seconds | Head of Contact Centre | Excludes calls abandoned before an agent could reasonably answer |

## Review triggers

The Head of Contact Centre reviews the schedule when:

- the service level misses its target in more than 30% of intervals in a month for any queue;
- agent attrition in a quarter exceeds 22% on an annualized basis;
- AHT changes by more than 8% for a queue over a quarter;
- the first contact resolution rate falls below its plan for two consecutive months.

## Worked example with current values

The general banking queue expects 380 calls in an interval, with AHT of 405 seconds.

1. Traffic A = 380 × 405 / 1,800 = 85.5 Erlangs.
2. For 80% in 45 seconds, 92 agents give a service level of 97.7% in the Erlang C model, so the service level target is met with room to spare.
3. The occupancy cap of 86.5% requires at least 85.5 / 0.865 = 98.8, so 99 agents. Occupancy at 99 agents is 86.4%.
4. Agents to schedule = 99 / (1 − 0.315) = 144.5, rounded up to 145.

For the cards queue, 150 calls in an interval with AHT of 480 seconds give A = 40.0 Erlangs. For 80% in 30 seconds 46 agents are needed, and the cap needs 47. Scheduled agents = 47 / 0.685 = 68.6, rounded up to 69. For the fraud queue, 60 calls with AHT of 540 seconds give A = 18.0 Erlangs. For 90% in 20 seconds 25 agents are needed, and the cap only needs 21, so the service level decides: 25 agents and 37 scheduled.
