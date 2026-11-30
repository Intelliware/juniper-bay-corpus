---
title: "Intraday Liquidity Monitoring: Steering Committee Status Report"
id: intraday-liquidity-monitoring-status-report
division: treasury
classification: confidential:treasury
doc_type: programme-status
owner: "Group Treasurer"
version: "1.0"
effective: 2026-09-30
summary: "Steering committee status report for Intraday Liquidity Monitoring as of September 2026: budget, RAG, milestones, risks and decisions."
systems: [treasury-ops, keystone-alm, lynx-gateway, rtr-gateway, tributary]
policies: [liquidity-risk-policy]
related: [intraday-liquidity-monitoring-charter, treasury-quarterly-review-fy2026-q3, liquidity-risk-policy-limits-schedule, treasury-liquidity-management-overview, treasury-business-plan-fy2027]
---

# Intraday Liquidity Monitoring: Steering Committee Status Report

## Overall status

Overall RAG: **Amber** (previous report: Green). The delay is a data feed dependency on the payments platform, described below. Financial status is amber because the forecast exceeds budget.

## Budget

| Measure | Amount |
|---|---|
| Approved budget | CAD 9.4 million |
| Spend to date (as of September 30) | CAD 5.9 million |
| Forecast at completion | CAD 10.9 million |
| Forecast variance | CAD 1.5 million over budget |
| FY2027 spend requested in the business plan | CAD 5.0 million |

The overspend comes from extra build effort to connect the real-time payment feed from the Lynx Gateway and the RTR Gateway to Sounding Line and Keystone.

## Milestones

| Milestone | Date | Status |
|---|---|---|
| Design complete | February 2026 | Done |
| Payment-flow feed, first delivery | May 2026 | Done |
| First release: T+0 positions dashboard | December 2026 | At risk: two weeks late |
| Real-time intraday limit alerts | February 2027 | On track |
| Full go-live and decommission of the end-of-day report | April 2027 | On track |

## Risks and issues

1. **Payments data feed (issue):** the Lynx Gateway message format does not carry the settlement account needed for position attribution. Payments Technology will deliver a fix in October.
2. **Treasury Operations capacity (risk):** six hires are in the FY2027 plan; until then the team is running both the old and the new process.
3. **Alert fatigue (risk):** the early-warning alert level and the new internal alert of CAD 33 billion could trigger on routine days; thresholds will be reviewed after the first release.

## Decisions needed

The steering committee is asked to approve an additional CAD 1.5 million to complete the feed integration, taking the programme budget to CAD 10.9 million, and to confirm the revised first-release date.
