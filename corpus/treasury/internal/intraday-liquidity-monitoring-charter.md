---
title: "Intraday Liquidity Monitoring: Programme Charter"
id: intraday-liquidity-monitoring-charter
division: treasury
classification: internal
doc_type: programme-charter
owner: "Group Treasurer"
version: "1.1"
effective: 2026-01-15
review: 2027-01-15
summary: "Programme charter for moving from end-of-day to real-time intraday liquidity monitoring."
systems: [treasury-ops, keystone-alm, lynx-gateway, rtr-gateway, swift-gateway, tributary]
policies: [liquidity-risk-policy]
refers_to: [intraday-liquidity-monitoring-status-report]
related: [treasury-liquidity-management-overview, treasury-treasury-operations-overview, osfi-lar-compliance-mapping, lynx-gateway-system-overview, liquidity-risk-policy]
---

# Intraday Liquidity Monitoring: Programme Charter

## Problem

Juniper Bay's intraday liquidity usage is reported after the end of the day. During peak payment periods the Treasury Operations duty manager relies on manual extracts from Sounding Line and the payment gateways to judge how close the bank is to its intraday limits. As real-time payments grow, this view is too slow and too coarse.

## Objectives

1. Show intraday liquidity positions in near real time, by payment system and settlement account.
2. Alert Treasury Operations and Liquidity Management automatically when a limit or early-warning level is approached.
3. Support the intraday monitoring tools expected under OSFI's Liquidity Adequacy Requirements.
4. Retire the end-of-day report and its manual steps.

## Scope

In scope: the data feeds from the Lynx Gateway, the RTR Gateway and the SWIFT Gateway; position calculation in Sounding Line and Keystone; dashboards and alerts; the monitoring procedure in *Treasury Operations: Operating Procedure*. Out of scope: changes to payment system rules, and intraday liquidity for Juniper Bay Securities Inc.

## Milestones

1. Design complete.
2. Payment-flow feed first delivery.
3. First release: positions dashboard.
4. Real-time limit alerts.
5. Full go-live and decommissioning of the end-of-day report, planned for the second quarter of FY2027.

## Governance

Sponsor: Group Treasurer. Programme lead: Head of Treasury Operations. The steering committee includes the Head of Liquidity Management, a delegate of the Chief Operating and Technology Officer, the Head of Liquidity and IRRBB Oversight and the President, Juniper Bay Payments or a delegate. Status, budget and decisions are reported to the steering committee monthly; see *Intraday Liquidity Monitoring: Steering Committee Status Report*.

## Dependencies

Payment message data from the gateways, Tributary for reference data, the Treasury Operations hiring plan, and Technology and Operations capacity for Sounding Line change.

## Risks

- Gateway message formats may lack the data needed to attribute positions.
- Alert thresholds may produce false positives until tuned.
- Treasury Operations must run the old and new processes in parallel for several months.
