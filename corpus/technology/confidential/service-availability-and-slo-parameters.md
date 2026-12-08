---
title: "Service Availability, SLOs and Error Budgets: Parameter Schedule"
id: service-availability-and-slo-parameters
division: technology
classification: confidential:technology
doc_type: parameter-schedule
owner: "Head of IT Service Management"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "Current SLO targets and error budgets by resilience tier, the degraded-service weight and the budget thresholds that trigger review and change freezes."
systems: [service-desk, lookout]
refers_to: [service-availability-and-slo]
related: [technology-strategy-fy2027, technology-quarterly-review-fy2026-q4, incident-mgmt-standard, technology-it-service-management-procedure]
supersedes: [service-availability-and-slo-parameters-v1]
---

# Service Availability, SLOs and Error Budgets: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Service Availability, SLOs and Error Budgets* methodology. The Technology and Cyber Risk Committee approves them annually and whenever a tier assignment changes. The tier 1 target is the FY2027 target for tier 1 channel availability, which is set in the technology strategy; this schedule applies it to each service.

## Current parameters

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Tier 1 SLO | 99.964 percent (error budget of 15.55 minutes in a 30-day window) | 2026-11-01 | 99.94 percent | Technology and Cyber Risk Committee | Set by the FY2027 strategy target |
| Tier 2 SLO | 99.91 percent (error budget of 38.88 minutes) | 2026-06-01 | 99.88 percent | Technology and Cyber Risk Committee | Tier 2 services support tier 1 channels |
| Tier 3 SLO | 99.65 percent (error budget of 151.2 minutes) | 2026-06-01 | 99.5 percent | Technology and Cyber Risk Committee | Reflects the move of internal services to Skyward |
| Tier 4 SLO | 98.9 percent (error budget of 475.2 minutes) | 2026-06-01 | 98.5 percent | Technology and Cyber Risk Committee | Business-hours services with manual workarounds |
| Error budget window | 30 rolling days, 43,200 minutes | 2026-06-01 | calendar month | Technology and Cyber Risk Committee | Rolling windows avoid month-end effects |
| Degraded-service weight | Degraded-service weight of 0.4 | 2026-06-01 | 0.5 | Head of IT Service Management | Aligns with the severity classification in the incident standard |
| Review threshold | Service owner review when 60 percent of the error budget is consumed | 2026-06-01 | 70 percent | Technology and Cyber Risk Committee | Earlier warning |
| Change freeze threshold | Non-urgent change is frozen when 85 percent of the error budget is consumed | 2026-06-01 | 100 percent | Technology and Cyber Risk Committee | Keeps a reserve for incidents |

Tier 1 channel availability results for FY2026 are reported in the quarterly reviews.

## Review triggers

IT Service Management reopens the schedule when:

- a service moves tier or a new tier 1 service goes live;
- tier 1 availability misses its target in two consecutive quarters;
- the Operational Resilience Framework changes impact tolerances;
- incident analysis shows that the degraded-service weight overstates or understates client impact.

## Worked example with current values

A tier 1 service in a 30-day window has one full outage of 8 minutes and one degraded period of 14 minutes.

1. Error budget = (1 − 0.99964) × 43,200 = 15.552 minutes.
2. Weighted downtime = 8 × 1.0 + 14 × 0.4 = 13.6 minutes.
3. Availability = (43,200 − 13.6) ÷ 43,200 = 99.968 percent, above the SLO.
4. Budget consumed = 13.6 ÷ 15.552 = 87.4 percent. That exceeds the 85 percent threshold, which is 13.22 minutes, so non-urgent change is frozen. The remaining budget is 1.952 minutes.
