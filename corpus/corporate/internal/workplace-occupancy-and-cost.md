---
title: "Workplace Occupancy and Cost per Seat"
id: workplace-occupancy-and-cost
division: corporate
classification: internal
doc_type: calculation-methodology
owner: "Head of Real Estate and Facilities"
version: "1.4"
effective: 2026-04-01
review: 2027-04-01
summary: "How Real Estate and Facilities measures office utilization from badge and sensor data, sets seat-sharing ratios, calculates cost per seat and per square foot and tests consolidation business cases."
systems: [facilities]
policies: [hybrid-work]
refers_to: [workplace-occupancy-and-cost-parameters]
related: [hybrid-work, workplace-consolidation-charter, workplace-consolidation-status-report, corporate-real-estate-and-facilities-procedure, facilities-system-overview]
---

# Workplace Occupancy and Cost per Seat

## Purpose and scope

This methodology explains how Real Estate and Facilities measures how much of its office space Juniper Bay actually uses, how many seats each site needs and what a seat costs. It applies to corporate offices that are owned or leased, not to retail branches or data centres. The results feed the Workplace Consolidation programme, the divisions' space planning under the *Hybrid Work Policy* and the business cases for taking on or giving up sites. Bearings holds the site, seat and cost records, and the physical access system supplies badge data.

## Formula

Step 1. Daily occupancy, from badge-ins corrected against sensors:

```text
Daily occupancy = Unique badge-ins on the day × Sensor correction factor
Sensor correction factor = Sensor headcount ÷ Badge-ins on days when both are available
```

Step 2. Utilization:

```text
Average utilization = Average daily occupancy on working days ÷ Seats
Peak utilization    = 90th percentile of daily occupancy over the quarter ÷ Seats
```

Step 3. Seat-sharing ratio and seat requirement:

```text
Seat-sharing ratio = Assigned employees ÷ Seats
Seats required     = Assigned employees ÷ Target seat-sharing ratio
Surplus seats      = Seats − Seats required
```

Step 4. Cost:

```text
Cost per seat        = Annual occupancy cost ÷ Seats
Cost per square foot = Annual occupancy cost ÷ Rentable square feet
Density              = Rentable square feet ÷ Seats
```

Step 5. Consolidation business case:

```text
Annual saving = Annual cost of the site exited − Incremental annual cost at receiving sites
Payback (years) = One-time cost (moves, fit-out, exit and restoration) ÷ Annual saving
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Unique badge-ins | Distinct badges used to enter the site on the day | count | Physical access integration in Bearings |
| Sensor headcount | People counted by desk and floor sensors on the day | count | Sensor feed |
| Seats | Bookable and assigned workstations, excluding meeting rooms, lockers and quiet rooms | count | Bearings |
| Assigned employees | Employees and contractors whose home site is this site | count | Crewlist and Bearings |
| Annual occupancy cost | Rent or ownership cost, property taxes, utilities, cleaning, security, maintenance and depreciation of fit-out | CAD | Anchor |
| Rentable square feet | Space measured to the standard for the site | square feet | Lease and building records |
| Target seat-sharing ratio | Planned number of assigned employees per seat | ratio | Parameter schedule |

## Conventions

- Working days are business days when the site is open, excluding the federal holidays and days when the site is closed for an emergency. Weeks with fewer than three working days are excluded from the peak calculation.
- Utilization is measured quarterly and is reviewed with a trailing four-quarter view so seasonal effects are visible.
- Peak utilization uses the 90th percentile rather than the maximum, so that one-off events do not decide how much space is kept.
- Badge data is aggregated by site and day only. The method does not report on individuals, and employee-level data is not available to the people who use the results.
- Costs are annual and in Canadian dollars. Shared costs of a campus are allocated by seats or floor area, as set by the lease and recorded in Bearings.
- Costs that arise only because of the consolidation (moves, fit-out, exit and restoration) are one-time costs and are shown separately from running costs.
- Sites in leases that cannot be exited for several years are shown with the exit date and the cost of staying; the saving starts on that date.
- Ratios are shown to two decimals and utilization to one decimal.

## Worked example

Illustrative values, not current parameters.

1. A site has 600 seats and 1,150 assigned employees. On the 90th-percentile day, 440 unique badges are used, and sensors show a correction factor of 1.034. Occupancy = 440 × 1.034 = 454.96, rounded to 455.
2. Peak utilization = 455 ÷ 600 = 75.8 percent. The seat-sharing ratio is 1,150 ÷ 600 = 1.92.
3. Annual occupancy cost is CAD 4,920,000 and the site has 36,000 rentable square feet. Cost per seat = CAD 8,200. Cost per square foot = CAD 136.67. Density = 60 square feet per seat.
4. A second site costs CAD 4,200,000 a year and could be exited if its staff move to receiving sites at an incremental cost of CAD 1,100,000 a year. Annual saving = 4,200,000 − 1,100,000 = CAD 3,100,000.
5. The one-time cost is CAD 11,200,000, so payback = 11,200,000 ÷ 3,100,000 = 3.61 years.

## Parameters

The calibrated parameters are the target seat-sharing ratios for hubs and satellite sites, the utilization thresholds that trigger a review or flag pressure on capacity, the cost-per-seat review ceiling and the payback hurdle. Current values are in the *Workplace Occupancy and Cost per Seat: Parameter Schedule*.

## Controls and governance

- The Head of Real Estate and Facilities owns the method. The Workplace Consolidation steering committee uses it and approves business cases above the delegated limits.
- Sensor correction factors are re-tested each year with a manual count on sample days.
- Finance reconciles occupancy cost to Anchor each quarter.
- Privacy is protected by the aggregation rules above and checked with the Privacy Office when a new data source is added.

## Regulatory basis

There is no regulatory formula for office utilization. Badge and sensor data are personal information handled under the Personal Information Protection and Electronic Documents Act and the bank's privacy policies, which is why only aggregates are used. Accounting for leases follows IFRS 16.

## Related documents

*Hybrid Work Policy*; *Workplace Consolidation: Programme Charter*; *Workplace Consolidation: Steering Committee Status Report*; *Site Closure and Decommissioning Procedure*; *Bearings System Overview*.
