---
title: "Trading Limit Breach Escalation"
id: sop-limit-breach-escalation
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Capital Markets Middle Office"
version: "2.0"
effective: 2026-05-25
review: 2027-05-25
summary: "How trading limit breaches are detected, classified as active or passive, approved for temporary increases and reported on time."
systems: [meridian-risk, crestline]
policies: [trading-limits-policy, market-risk-policy]
refers_to: [market-risk-var-and-es, market-risk-var-and-es-parameters, trading-limits-policy-limits-schedule]
related: [trading-limits-policy, cm-risk-committee-terms-of-reference, sop-daily-pnl-signoff, risk-market-risk-overview]
---

# Trading Limit Breach Escalation

## Purpose

Trading desks work within limits on risk, position size and loss. This procedure says how a breach is found, how it is classified, who may approve a temporary increase, and how fast it must be reported. It applies the *Trading Book Limits and Delegation Policy* and leaves the limit values and authorities to its schedule.

## Scope

All limits monitored in Meridian: value at risk, stressed value at risk, sensitivity and notional limits, concentration, loss triggers and counterparty exposure limits for the trading book.

## Roles

| Role | Responsibility |
|---|---|
| Market Risk monitor | Watches limit reports and calls desks on breaches |
| Desk head | Explains and cures the breach, requests temporary increases |
| Middle Office limit coordinator | Records the breach and the actions in the breach log |
| Head of Market Risk | Approves temporary increases within delegated authority |
| Group Head, Capital Markets | Approves increases above the Head of Market Risk's authority |

## Trigger and frequency

Meridian checks limits continuously for intraday limits and at the end of the day for overnight limits. Reports are reviewed twice daily.

## Before you start

Access to Meridian limit utilisation and Crestline positions, and the breach log template.

## Procedure

1. **Detect.** Meridian flags any utilisation above a limit. The Market Risk monitor confirms the figure and the cause with the desk before acting.
2. **Classify.** An active breach arises from a new trade or a decision of the desk. A passive breach is caused by market movement, a change in limit methodology or data. Record the class.
3. **Notify.** The monitor calls the desk head and notifies the limit coordinator. For an active breach the desk head must stop adding to the position.
4. **Choose the response.** The desk head selects one of three: reduce the risk to within the limit, request a temporary increase, or request a permanent limit change.
5. **Approve a temporary increase.** Temporary increases need written approval from the Head of Market Risk, or the Group Head, Capital Markets above the delegated amount in *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*. The approval states the new level, the end date and the reason.
6. **Cure.** Track the position back inside the limit by the approved date. The monitor reconfirms in Meridian.
7. **Report.** The limit coordinator reports each active breach and each long-running passive breach to the Capital Markets Risk Committee in the timeline set in the policy. Breaches above the Chief Risk Officer reporting level are told to the Chief Risk Officer the same day.
8. **Review.** Repeated breaches by a desk are reviewed by the Head of Market Risk for causes and consequences.

## Controls

No temporary increase without written approval; trader cannot change a limit in Meridian; expiry dates on increases are enforced automatically; the breach log is reconciled to Meridian monthly.

## Exceptions and escalation

An unapproved breach left open past the cure period, a breach caused by data error or a breach by a desk head personally goes to the Chief Risk Officer. A limit breach linked to a possible control failure also goes to Operational Risk.

## Records

Breach log, approvals and reports to committees are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Breaches notified on the day, temporary increases with end dates, breaches cured on time, repeat breaches per desk.

## Related documents

*Trading Book Limits and Delegation Policy*, *Capital Markets Risk Committee: Terms of Reference*, *Market Risk Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-09-15 | Active and passive classes defined | Head of Capital Markets Middle Office |
| 2.0 | 2026-05-25 | Reporting steps updated | Head of Capital Markets Middle Office |
