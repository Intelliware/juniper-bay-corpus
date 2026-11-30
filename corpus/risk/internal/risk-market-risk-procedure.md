---
title: "Daily Market Risk Limit Monitoring and Excess Escalation Procedure"
id: risk-market-risk-procedure
division: risk
classification: internal
doc_type: procedure
owner: "Head of Market Risk"
version: "3.1"
effective: 2026-05-04
review: 2027-05-04
summary: "How Market Risk produces the daily limit report, investigates limit excesses and escalates them."
systems: [meridian-risk, crestline, market-data-hub]
policies: [market-risk-policy, trading-limits-policy]
refers_to: [market-risk-policy-limits-schedule]
related: [risk-market-risk-overview, meridian-risk-system-overview, trading-limits-policy, risk-enterprise-risk-and-risk-appetite-procedure]
---

# Daily Market Risk Limit Monitoring and Excess Escalation Procedure

## Purpose and scope

This procedure sets out how Market Risk monitors trading limits each business day and deals with excesses. It applies to all desks in Capital Markets and to treasury positions subject to the Market Risk Policy. Limit values, tolerances and the authority to approve temporary excesses are in the *Market Risk Policy: Limits and Delegated Authorities Schedule* and the *Trading Book Limits and Delegation Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Market risk analyst | Runs and reviews the daily process |
| Desk risk officer | Explains positions with the desk head |
| Desk head | Accountable for staying within limits |
| Head of Market Risk | Approves temporary excesses within delegation |
| Chief Risk Officer | Informed of material excesses; approves above delegation |

## Steps

1. **Load.** At the end of the trading day, Meridian loads positions from Crestline and prices from the market data hub.
2. **Reconcile.** The analyst confirms the position and price feeds are complete and compares position totals with the front office books; breaks are resolved or flagged before reporting.
3. **Calculate.** Meridian produces VaR, stressed VaR, sensitivities and concentration measures against each limit.
4. **Review.** The analyst reviews the output for anomalies, such as a large day-on-day change, and checks that back-testing exceptions are noted.
5. **Publish.** The daily limit report is published by 8 a.m. Eastern with usage shown as a percentage of limit and a traffic-light status.
6. **Detect excess.** Any usage above 100 percent of a limit is an excess. Usage at levels set in the schedule for early warning triggers a conversation with the desk.
7. **Notify.** The analyst telephones the desk risk officer and desk head and emails the Head of Market Risk within the hour.
8. **Investigate.** The desk risk officer establishes whether the excess is active or passive, the cause and the expected duration.
9. **Resolve.** The desk reduces the position, or seeks approval of a temporary excess. Approval follows the delegation in the schedule and is recorded in Meridian.
10. **Escalate.** Excesses lasting beyond the cure period, or any excess of a Board-level market limit, are reported to the Chief Risk Officer and logged as a breach under the *Quarterly Risk Appetite Breach Reporting and Cure Procedure*.

## Controls

- Daily completeness check on feeds, with a manual fallback if a feed fails.
- Independent price verification on a monthly cycle with Finance.
- Monthly review of temporary excesses and their approvals.
- Weekly reconciliation of Meridian limits to the approved limit register.

## Records

The daily report, excess log and approvals are kept in Meridian and in Bulwark for breaches, retained under the Records Management and Retention Policy.
