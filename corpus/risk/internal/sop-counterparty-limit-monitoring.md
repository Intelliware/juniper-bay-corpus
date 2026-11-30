---
title: "Counterparty Limit Monitoring"
id: sop-counterparty-limit-monitoring
division: risk
classification: internal
doc_type: sop
owner: "Head of Wholesale Credit Risk"
version: "2.6"
effective: 2026-04-13
review: 2027-04-13
summary: "How Wholesale Credit Risk monitors daily counterparty exposure against limits, approves excesses and reviews wrong-way risk."
systems: [meridian-risk, riskrate]
policies: [credit-risk-policy, wholesale-credit-policy, trading-limits-policy]
refers_to: [counterparty-credit-exposure, counterparty-credit-exposure-parameters]
related: [sop-credit-concentration-reporting, wholesale-credit-policy, wholesale-credit-policy-limits-schedule, risk-wholesale-credit-risk-procedure]
---

# Counterparty Limit Monitoring

## Purpose

To make sure that credit exposure to trading and derivatives counterparties stays inside the limits approved for each counterparty, and that excesses and wrong-way risk are found and dealt with the same day.

## Scope

Derivatives, securities financing and settlement exposure to banks, dealers, funds, corporates and central counterparties. Lending exposure is monitored under the concentration reporting procedure.

## Roles

| Role | Responsibility |
|---|---|
| Counterparty credit analyst | Runs the daily exception review and contacts the desks |
| Senior credit officer | Approves temporary excesses within delegated authority |
| Head of Wholesale Credit Risk | Approves larger excesses and escalates to the Senior Credit Committee |
| Relationship credit officer | Maintains the counterparty's rating and limit in RiskRate |
| Trading desk head | Reduces or hedges exposure when asked |

## Trigger and frequency

Daily, after the exposure run completes. The exception review is finished by 11:00 ET. Wrong-way risk is reviewed weekly and whenever a rating action or market event touches a counterparty.

## Procedure

1. The analyst checks in Meridian that the overnight exposure run covered all netting sets and closed with no failed trades.
2. The analyst reviews the utilization report: potential future exposure against the approved limit for each counterparty, by tenor bucket.
3. The analyst lists every counterparty at or above the warning level, and every excess, with the cause: new trade, market move, collateral shortfall or limit change.
4. For each excess, the analyst contacts the trading desk and records whether the desk will reduce the exposure, add collateral or ask for a temporary excess.
5. A request for a temporary excess is recorded in RiskRate with the amount, reason, expiry and the proposed mitigation. The senior credit officer decides within delegated authority.
6. Excesses above the senior credit officer's authority go to the Head of Wholesale Credit Risk the same day. Material excesses are reported to the Senior Credit Committee at its next meeting.
7. Each week, the analyst reviews counterparties for wrong-way risk: where exposure rises when credit quality falls, for example a trade referencing the counterparty or its sector.
8. For specific wrong-way risk, the analyst confirms the trade is in a separate netting set and has been approved under the Wholesale Credit Policy.
9. The relationship credit officer updates the internal rating in RiskRate when an event requires it. The analyst re-runs exposure and confirms the limit still holds.
10. The analyst closes each excess record once exposure is back inside the limit, or the approval expires.

## Controls

- Daily completeness check on trades and netting agreements against Crestline.
- Excesses cannot be approved by the person who requested them.
- Expired temporary excesses flag automatically in RiskRate.
- Monthly review of the excess log by the Head of Wholesale Credit Risk.

## Exceptions and escalation

If the exposure run fails or is incomplete, the analyst uses the prior day's exposure with a documented add-on and informs the Head of Wholesale Credit Risk. An excess that persists beyond its approved expiry is reported to the Chief Risk Officer. A counterparty default or downgrade event triggers the same-day escalation path in the *Wholesale Credit Policy*.

## Records

Daily reports, approvals and wrong-way review notes are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Exception review by 11:00 ET; number and age of open excesses; percentage of excesses resolved within the approval period.

## Related documents

*Counterparty Credit Exposure and SA-CCR*; its parameter schedule; *Wholesale Credit Policy: Limits and Delegated Authorities Schedule*, which holds approval authorities.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.5 | 2025-10-06 | Weekly wrong-way review added | Head of Wholesale Credit Risk |
| 2.6 | 2026-04-13 | Expiry flags in RiskRate | Chief Risk Officer |
