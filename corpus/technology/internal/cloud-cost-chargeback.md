---
title: "Cloud and Infrastructure Cost Chargeback"
id: cloud-cost-chargeback
division: technology
classification: internal
doc_type: calculation-methodology
owner: "Head of Infrastructure and Cloud"
version: "1.5"
effective: 2026-08-01
review: 2027-08-01
summary: "How Infrastructure and Cloud derives unit rates for compute, storage and network, allocates tagged and shared costs, amortizes commitment discounts and charges or shows back cost to business lines."
systems: [cloud-platform, private-cloud, anchor]
policies: [cloud-standard]
refers_to: [cloud-cost-chargeback-parameters]
related: [cloud-standard, cloud-platform-system-overview, private-cloud-system-overview, technology-infrastructure-and-cloud-procedure, cloud-migration-wave-3-charter]
---

# Cloud and Infrastructure Cost Chargeback

## Purpose and scope

This methodology explains how Infrastructure and Cloud turns the cost of running Skyward (the public-cloud landing zone) and Drydock (the private cloud) into a monthly charge for each application and business line. It applies to compute, memory, storage and network usage in both platforms. The business lines see the result in their monthly financial pack, Finance books it in Anchor, and application owners use it to decide where to run a workload. Mainframe consumption is charged under a separate method.

## Formula

Step 1. Unit rate, set once a year for each resource type k on each platform:

```text
Unit rate(k) = (Direct cost pool(k) + Monthly commitment amortization(k)) ÷ (Billable units(k) × Target utilization)
```

Step 2. Direct charge for an application in a month:

```text
Direct charge = Σ over resources (Quantity × Unit rate) × (1 + Untagged surcharge) for untagged resources
```

Step 3. Shared platform overhead, for security tooling, monitoring, networking backbone and platform engineering:

```text
Overhead charge = Overhead rate × Direct charge
Monthly charge  = Direct charge + Overhead charge
```

Step 4. Commitment amortization and utilization:

```text
Monthly commitment amortization = Commitment cost ÷ Months in the commitment term
Commitment utilization          = Committed capacity used ÷ Committed capacity purchased
Unused commitment cost          = (1 − Commitment utilization) × Monthly commitment amortization
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Direct cost pool | Month's cost of the resources behind a rate: hardware depreciation, licences, facilities and provider invoices | CAD | Anchor, provider invoices |
| Billable units | Capacity offered to applications | vCPU-months, GB-months, TB transferred | Platform inventory in Skyward and Drydock |
| Target utilization | Share of capacity expected to be consumed, which sets how much idle capacity is priced into the rate | percent | Parameter schedule |
| Quantity | Metered usage for the application in the month | vCPU-months, GB-months, TB | Tagged metering data |
| Untagged surcharge | Uplift on the cost of resources with missing or invalid ownership tags | percent | Parameter schedule |
| Overhead rate | Rate that recovers shared platform cost | percent | Parameter schedule |
| Commitment cost | Price paid for reserved capacity or committed spend | CAD | Skyward commercial records |

## Conventions

- The charging month runs from the first to the last day of the calendar month, in Canadian dollars. Provider costs in foreign currency are converted at the rate Finance fixes at the start of the fiscal year.
- Usage is metered hourly and summed to monthly units. A vCPU-month is 730 hours.
- Tags identify the application, business line and environment. Resources without a valid tag in the first week of the month are treated as untagged for the month and charged with the surcharge.
- Shared costs that cannot be traced to an application are allocated in proportion to each application's direct charge.
- Commitment discounts are amortized straight line over the commitment term, and the benefit goes to all users of the pool. The unused part of a commitment is a cost of Infrastructure and Cloud and is not charged to applications.
- Production workloads in tiers 1 to 3 are charged. Development and test workloads are shown back to owners for the first full quarter after onboarding, and charged afterward.
- Rates are fixed for the fiscal year; a mid-year change needs the agreement of the Chief Financial Officer.
- A zero or negative billable-unit count is a data error and stops the rate calculation.

## Worked example

Illustrative values, not current parameters.

1. A compute pool costs CAD 1,150,000 a month, a three-year commitment of CAD 1,116,000 is amortized at CAD 31,000 a month, there are 40,000 billable vCPU-months and the illustrative target utilization is 80 percent. Unit rate = (1,150,000 + 31,000) ÷ (40,000 × 0.80) = CAD 36.906, or CAD 36.91 per vCPU-month.
2. The commitment would cost CAD 42,000 a month at on-demand prices, so it saves CAD 11,000 a month. If only 85 percent is used, the unused cost is 0.15 × 31,000 = CAD 4,650, which Infrastructure and Cloud absorbs.
3. An application uses 120 vCPU, 480 GB of memory, 6,000 GB of block storage and 20 TB of network egress. At illustrative rates of CAD 30.00 per vCPU-month, 4.00 per GB-month of memory, 0.15 per GB-month of block storage and 50.00 per TB, the direct charge is 3,600 + 1,920 + 900 + 1,000 = CAD 7,420.00.
4. Resources costing CAD 500 of that are untagged. At an illustrative 5 percent surcharge, the surcharge is CAD 25.00 and the direct charge is CAD 7,445.00.
5. At an illustrative overhead rate of 6 percent, the overhead is CAD 446.70 and the monthly charge is CAD 7,891.70.

## Parameters

The calibrated parameters are the FY2027 unit rates for compute, memory, block storage, object storage and network egress, the shared platform overhead rate, the untagged surcharge and the commitment utilization target. Current values are in the *Cloud and Infrastructure Cost Chargeback: Parameter Schedule*.

## Controls and governance

- The Head of Infrastructure and Cloud owns the method; the Chief Financial Officer approves the annual rate card.
- Finance reconciles the total charged to the total cost of each pool each month, with recovery between 97 and 103 percent explained in the pack.
- Tag compliance is reported monthly; a business line can dispute a charge within 30 days.
- Commitment purchases follow the *Cloud Security and Adoption Standard* and are approved under the procurement delegations.

## Regulatory basis

There is no regulatory formula for chargeback. The method supports OSFI Guideline B-10 on third-party risk and Guideline B-13 by keeping a complete inventory of platform use and its cost.

## Related documents

*Cloud Security and Adoption Standard*; *Skyward System Overview*; *Drydock System Overview*; *Public Cloud Account Provisioning Procedure*; *Cloud Migration Wave 3: Programme Charter*.
