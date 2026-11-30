---
title: "Quarterly Capacity Review"
id: sop-capacity-review
division: technology
classification: internal
doc_type: sop
owner: "Head of Infrastructure and Cloud"
version: "2.0"
effective: 2026-02-23
review: 2027-02-23
summary: "The quarterly cycle that forecasts demand, compares it with mainframe and private-cloud capacity, and turns the gap into approved actions and purchases."
systems: [mainframe, private-cloud]
policies: [operational-resilience-framework, change-mgmt-standard]
refers_to: [capacity-planning, capacity-planning-parameters]
related: [technology-infrastructure-and-cloud-procedure, mainframe-modernization-charter, sop-batch-monitoring, sop-cloud-account-provisioning, operational-resilience-framework]
---

# Quarterly Capacity Review

## Purpose

Running out of capacity is a predictable failure. This procedure makes Infrastructure and Cloud look ahead every quarter at the processing, memory, storage and network the bank will need, compare it with what it has on Bedrock and Drydock, and decide in time what to buy, move or retire.

## Scope

The mainframe environment (Bedrock), the private cloud in the two primary data centres (Drydock), including compute, storage and the container platform. Public-cloud capacity is elastic and is governed by budgets under the *Cloud Account Provisioning and Guardrails* procedure. The method is in the *Infrastructure Capacity Planning* methodology; the headroom thresholds and growth parameters are in its confidential parameter schedule.

## Roles

| Role | Responsibility |
|---|---|
| Capacity planner | Collects data, runs the forecast, writes the review pack |
| Platform owners (mainframe, virtualization, storage, container platform) | Provide utilisation data and options |
| Application Engineering and division technology leads | Provide demand drivers: new products, volumes, migrations |
| Head of Infrastructure and Cloud | Chairs the review; approves actions inside budget |
| Finance business partner | Checks costs and budget |
| Technology Resilience | Checks that capacity supports recovery scenarios |
| Chief Operating and Technology Officer | Approves purchases above the delegated limit |

## Trigger and frequency

The review is held each quarter within the first six weeks after quarter end. An out-of-cycle review is held when a major launch, a migration wave or a forecast breach is announced.

## Before you start

The capacity planner needs monitoring history for the quarter, the demand plan from divisions, the migration schedule, the current parameter schedule, the previous review's actions and the vendor lead times from procurement.

## Procedure

1. **Request demand.** Two weeks before the review, the capacity planner asks technology leads for volume forecasts, launches, retirements and seasonal peaks.
2. **Collect utilisation.** The planner extracts utilisation, peak and trend data for each platform from monitoring and checks for gaps or outages that distort the data.
3. **Prepare the forecast.** The planner runs the forecast under the methodology, producing base, high and low cases and the projected date each resource reaches its threshold.
4. **Compare with thresholds.** Each resource is rated against the thresholds in the parameter schedule. Resources projected to cross a threshold within the planning horizon are flagged.
5. **Add resilience needs.** Technology Resilience confirms whether capacity is enough to run in failover mode, as described in the system's recovery plan and the latest test.
6. **Develop options.** Platform owners propose options for each flagged resource: tune, rebalance, reclaim unused capacity, defer demand, upgrade or buy. Each option has cost, lead time and risk.
7. **Hold the review.** The Head of Infrastructure and Cloud chairs the meeting and decides on actions within budget, recording owners and due dates in Deckhand.
8. **Raise purchases.** Where hardware or licences are needed, the planner prepares the business case with Finance and passes it through the approval limits in the *Signing and Approval Authorities Policy*.
9. **Change plan.** Approved work is scheduled through change control and the planner tracks lead times against the projected threshold date.
10. **Report.** The planner issues the review pack to the Technology and Cyber Risk Committee, with exceptions and forecast accuracy.
11. **Follow up.** At the next review the planner reports on each action and compares forecast to actual to improve the method.

## Controls

- Forecasts use the approved method and parameters; any manual override is logged with a reason and approved by the Head of Infrastructure and Cloud.
- Capacity data is taken from monitoring directly, not retyped.
- The planner does not approve spending; the approver is independent.
- Forecast accuracy is reviewed annually by Technology Resilience.

## Exceptions and escalation

A resource projected to cross its critical threshold before lead time allows mitigation is escalated the same day to the Chief Operating and Technology Officer's office, with options and the risk to services. A threshold breach in production follows *Major Incident Management* if service is affected.

## Records

Review packs, forecasts, decisions and actions are kept in Deckhand and the shared capacity repository under the *Records Management and Retention Policy*.

## Service levels and measures

Reviews held on time; actions closed by date; forecast error by platform; production incidents caused by capacity (target zero).

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-02-24 | Added resilience check | Head of Infrastructure and Cloud |
| 2.0 | 2026-02-23 | Added forecast-versus-actual follow-up | Chief Operating and Technology Officer |
