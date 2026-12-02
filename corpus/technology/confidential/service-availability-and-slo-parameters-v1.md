---
title: "Service Availability, SLOs and Error Budgets: Parameter Schedule (superseded)"
id: service-availability-and-slo-parameters-v1
division: technology
classification: confidential:technology
doc_type: parameter-schedule
owner: "Head of IT Service Management"
version: "2.0"
effective: 2025-12-01
review: 2026-06-01
summary: "Superseded version of the Service Availability, SLOs and Error Budgets: Parameter Schedule, in force from 2025-12-01 until 2026-06-01."
systems: [service-desk, lookout]
refers_to: [service-availability-and-slo-parameters, service-availability-and-slo]
related: [service-availability-and-slo-parameters, incident-mgmt-standard, technology-it-service-management-procedure]
superseded_by: service-availability-and-slo-parameters
---

# Service Availability, SLOs and Error Budgets: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-12-01 until 2026-06-01, when version 2.1 replaced it. The schedule changed again on 2026-11-01; the current *Service Availability, SLOs and Error Budgets: Parameter Schedule*, version 2.2, holds the values in force now. Use the current schedule for any calculation, quote or decision made now. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the calibrated values behind the *Service Availability, SLOs and Error Budgets* methodology. The Technology and Cyber Risk Committee approves them annually and whenever a tier assignment changes.

## Parameters

| Parameter | Value | Effective | Approved by |
|---|---|---|---|
| Tier 1 SLO | 99.94 percent | 2025-12-01 | Technology and Cyber Risk Committee |
| Tier 2 SLO | 99.88 percent | 2025-12-01 | Technology and Cyber Risk Committee |
| Tier 3 SLO | 99.5 percent | 2025-12-01 | Technology and Cyber Risk Committee |
| Tier 4 SLO | 98.5 percent | 2025-12-01 | Technology and Cyber Risk Committee |
| Error budget window | calendar month | 2025-12-01 | Technology and Cyber Risk Committee |
| Degraded-service weight | Degraded-service weight of 0.5 | 2025-12-01 | Head of IT Service Management |
| Review threshold | Service owner review when 70 percent of the error budget is consumed | 2025-12-01 | Technology and Cyber Risk Committee |
| Change freeze threshold | Non-urgent change is frozen when 100 percent of the error budget is consumed | 2025-12-01 | Technology and Cyber Risk Committee |

Tier 1 channel availability results for FY2026 are reported in the quarterly reviews.

## Review triggers

IT Service Management reopens the schedule when:

- a service moves tier or a new tier 1 service goes live;
- tier 1 availability misses its target in two consecutive quarters;
- the Operational Resilience Framework changes impact tolerances;
- incident analysis shows that the degraded-service weight overstates or understates client impact.
