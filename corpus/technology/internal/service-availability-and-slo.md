---
title: "Service Availability, SLOs and Error Budgets"
id: service-availability-and-slo
division: technology
classification: internal
doc_type: calculation-methodology
owner: "Head of IT Service Management"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How Technology and Operations measures availability with outage weighting, sets service level objectives by resilience tier, tracks error budgets and measures impact tolerance for important business services."
systems: [service-desk, lookout]
policies: [operational-resilience-framework, incident-mgmt-standard]
refers_to: [service-availability-and-slo-parameters]
related: [incident-mgmt-standard, operational-resilience-framework, technology-it-service-management-procedure, technology-technology-resilience-procedure, service-desk-system-overview]
---

# Service Availability, SLOs and Error Budgets

## Purpose and scope

This methodology explains how Technology and Operations measures the availability of a service, how a service level objective (SLO) and its error budget are derived, and how disruption is compared with the impact tolerance of an important business service. It applies to every service in the configuration database in Deckhand, with the strictest treatment for client-facing tier 1 services. IT Service Management produces the monthly availability report, the Technology and Cyber Risk Committee reads it, and service owners use the error budget to decide whether to ship change or to stabilise.

## Formula

Step 1. Weighted downtime for a window:

```text
Weighted downtime (minutes) = Σ over incidents (Duration in minutes × Impact weight)
```

The impact weight is 1.0 for a full outage, the measured share of failed transactions or affected users for a partial outage, and the degraded-service weight for an incident where the service works but outside its performance target.

Step 2. Availability:

```text
Availability = (Scheduled time − Weighted downtime) ÷ Scheduled time
```

Step 3. Error budget and consumption:

```text
Error budget (minutes) = (1 − SLO) × Scheduled time in the window
Budget consumed        = Weighted downtime ÷ Error budget
Burn rate              = Budget consumed ÷ Share of the window elapsed
```

Step 4. Impact tolerance, measured on a different basis from the SLO:

```text
Disruption = Continuous time from the start of the disruption to restoration of the important business service at the stated level
Within tolerance if Disruption ≤ Impact tolerance
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Scheduled time | Minutes in the window when the service is meant to be available, excluding approved maintenance windows | minutes | Deckhand service record |
| Duration | Minutes from the start of impact, as shown by monitoring, to restoration | minutes | Lookout and monitoring tools, confirmed in Deckhand incident records |
| Impact weight | Fraction of the service counted as lost during the incident | 0 to 1 | Incident manager's assessment, checked against transaction data |
| SLO | Target availability for the service's tier | percent | Parameter schedule |
| Window | Rolling period for the error budget | days | Parameter schedule |

## Conventions

- Time is measured in minutes, in Eastern Time, with each incident clipped to the window it overlaps. Partial minutes are rounded up to the next whole minute for the duration of each incident.
- Scheduled time is 24 hours a day for tier 1 and tier 2 services. For others it is the published service hours, and the weights apply only inside those hours.
- Planned maintenance counts against availability unless it was announced in advance under the change process and completed inside its window; overruns count in full.
- Monitoring gaps are not treated as availability. If a monitoring tool fails, the incident manager estimates the impact from client contacts and transaction data, and records the estimate.
- A dependency failure counts against the service that clients experience. The provider system's own record is kept separately.
- Availability is reported to three decimals for tier 1 and tier 2 services and to two for others, and rounded down.
- Impact tolerance is a maximum duration for a disruption, set under the *Operational Resilience Framework*. It is tested against continuous disruption, not weighted minutes, so a service can be inside its SLO and outside its impact tolerance.

## Worked example

Illustrative values, not current parameters. A service has an illustrative SLO of 99.9 percent over a 30-day window of 43,200 minutes.

1. Error budget = (1 − 0.999) × 43,200 = 43.2 minutes.
2. In the window, a full outage lasts 19 min (weight 1.0). A second incident lasts 49 min with 35 percent of transactions failing (weight 0.35).
3. Weighted downtime = 19 × 1.0 + 49 × 0.35 = 36.15 weighted minutes.
4. Availability = (43,200 − 36.15) ÷ 43,200 = 99.9163 percent, which reports as 99.916 percent. The service met its illustrative SLO.
5. Budget consumed = 36.15 ÷ 43.2 = 83.7 percent. If both incidents happened in the first 20 days (two thirds of the window), the burn rate is 0.8368 ÷ 0.6667 = 1.26, so the service is on course to overspend.
6. The 49-minute incident also exceeded an illustrative impact tolerance of 27 min for the important business service it supports, which is reported separately to the Operational Resilience programme.

## Parameters

The calibrated parameters are the SLO for each resilience tier, the error budget window, the degraded-service weight and the thresholds at which budget consumption triggers review and a change freeze. Current values are in the *Service Availability, SLOs and Error Budgets: Parameter Schedule*.

## Controls and governance

- The Head of IT Service Management owns the method. Changes go to the Technology and Cyber Risk Committee.
- Incident managers record the impact weight at closure. A second reviewer from Service Management checks every weight above zero for tier 1 services.
- Availability reports are reconciled with Deckhand incident records at month end.
- The Technology and Cyber Risk Committee sees services that have used their error budget, and the owner presents the plan to restore it.

## Regulatory basis

OSFI Guideline E-21 on operational resilience expects the bank to set impact tolerances for critical operations and to test against them. OSFI Guideline B-13 on technology and cyber risk expects monitoring and reporting of service availability and incidents.

## Related documents

*Technology and Cyber Incident Management Standard*; *Operational Resilience Framework*; *Major Incident Management Procedure*; *Disaster Recovery Test Planning and Execution Procedure*.
