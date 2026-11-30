---
title: "Best Execution Monitoring"
id: sop-best-execution-review
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Global Markets – Equities"
version: "2.1"
effective: 2026-02-23
review: 2027-02-23
summary: "How Capital Markets monitors best execution with transaction cost analysis and venue reviews, reports to the quarterly committee and reviews the policy annually."
systems: [equities-oms, flux-fx, comms-surveillance]
policies: [conflicts-of-interest, trading-limits-policy]
related: [sop-block-allocation, equity-trading-operating-guide, fx-services-operating-guide, capital-markets-global-markets-equities-overview]
---

# Best Execution Monitoring

## Purpose

Juniper Bay Securities must make reasonable efforts to obtain the best result for a client order, taking account of price, speed, likelihood of execution and cost. This procedure describes how the desks prove it: by measuring executions, reviewing the places where orders were sent, and holding a quarterly committee that reads the evidence and decides what changes.

## Scope

Client orders in equities handled in Spinnaker, electronic foreign exchange executed on Flux, and fixed-income client trades where fair pricing applies. Proprietary trading is out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Execution analyst | Runs transaction cost analysis, prepares the venue review |
| Desk head | Explains outliers and venue choices |
| Compliance surveillance analyst | Reviews alerts from Earshot and surveillance exception reports |
| Best Execution Committee chair | Leads the quarterly committee |
| Head of Global Markets – Equities | Owns the procedure and the policy |

## Trigger and frequency

Monitoring is continuous. The transaction cost analysis runs monthly, the committee meets each quarter and the policy is reviewed once a year.

## Before you start

You need execution data from Spinnaker and Flux, venue statistics from the venues and the arrival-price benchmarks provided by the analytics tool.

## Procedure

1. **Extract executions.** The execution analyst pulls all client executions for the month, with arrival price, fills, venues, fees and timestamps.
2. **Run the cost analysis.** Compute implementation shortfall against arrival price, slippage against volume-weighted average price, fill rate and the share of each order by venue. Group the results by desk, strategy, order size and client type.
3. **Flag outliers.** Mark orders whose cost is beyond the review level for their group. The desk head explains each outlier in writing within five business days.
4. **Review the venues.** Compare each venue on price improvement, fill quality, speed, rebates and fees, and market-impact signals. Record any venue whose quality has fallen.
5. **Check conflicts.** Confirm that routing choices do not favour a venue for fee or rebate reasons, and that any internalisation follows the order protection rules.
6. **Review communications and exceptions.** The Compliance analyst reviews Earshot alerts and manual-handling exceptions on client orders for fair treatment.
7. **Present to committee.** The analyst prepares the quarterly pack: cost trends, outliers, venue ranking, exceptions and proposed changes. The committee decides, and its minutes record any change to routing or algorithm settings.
8. **Update the policy.** Once a year the committee reviews the best execution policy, its factors and the list of venues, and approves changes through the Capital Markets Risk Committee.

## Controls

Independence: execution analysts do not report to the traders they review; data is extracted automatically and sampled against the venue's statements; every venue change has a recorded rationale.

## Exceptions and escalation

An outlier that is unexplained, a pattern of poor execution on one venue or a possible conflict goes to the Best Execution Committee chair. Findings that may breach the rules are escalated to Compliance for assessment.

## Records

Analysis, outlier explanations, committee packs and minutes are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Cost analysis delivered within ten business days after month end, outlier explanations received on time, committee actions closed, venue changes made following committee decisions.

## Related documents

*Block Order Allocation and Average Pricing*, *Foreign Exchange Services: Staff Operating Guide*, *Conflicts of Interest Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-06-23 | Added Flux fixed income and FX | Head of Global Markets – Equities |
| 2.1 | 2026-02-23 | Venue review criteria revised | Head of Global Markets – Equities |
