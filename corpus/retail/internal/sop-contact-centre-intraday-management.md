---
title: "Contact Centre Intraday Management"
id: sop-contact-centre-intraday-management
division: retail
classification: internal
doc_type: sop
owner: "Head of Contact Centre"
version: "2.0"
effective: 2026-08-03
review: 2027-08-03
summary: "How the real-time team monitors service level by interval, reforecasts, moves agents between queues, uses overflow and issues emergency messages."
systems: [chorus]
products: [credit-card, everyday-chequing, mobile-app]
policies: [bcm-standard, fair-treatment]
refers_to: [contact-centre-staffing, contact-centre-staffing-parameters]
related: [retail-contact-centre-procedure, sop-contact-centre-quality-monitoring, sop-online-banking-outage-comms, retail-contact-centre-overview]
---

# Contact Centre Intraday Management

## Purpose

A staffing plan is made weeks ahead, but call volumes change by the hour. This procedure describes what the real-time team does each day to keep the service level in each half-hour interval close to target: monitoring, reforecasting, moving people and communicating with the floor.

## Scope

All inbound voice queues routed through Chorus: general banking, cards, mortgages, collections inbound, fraud line and the digital support line. It covers the hours of operation, 07:00 to 22:00 ET, seven days a week. Long-term forecasting and scheduling are described in the *Contact Centre Staffing* method.

## Roles

| Role | Responsibility |
|---|---|
| Real-Time Analyst | Monitors queues and makes adjustments |
| Real-Time Lead | Approves queue moves, overtime calls and overflow |
| Contact Centre Manager on duty | Approves emergency messages and schedule changes |
| Workforce Planner | Provides the day's forecast and the open-time options |
| Team Leaders | Release agents from coaching and meetings on request |

## Trigger and frequency

Continuous during opening hours. The real-time desk reviews the full day at 06:30 ET and each interval from 07:00 ET.

## Procedure

1. **Open the day.** At 06:30 ET the Real-Time Analyst loads the day's forecast and schedule into the Chorus wallboard and checks that every skill group has staff logged in by 07:00.
2. **Watch the intervals.** Every half-hour, compare volume, average handling time, service level and abandonment with forecast. A variance above the tolerance in the *Contact Centre Workforce Forecast and Staffing: Parameter Schedule* is a trigger.
3. **Reforecast.** If the variance continues over two intervals, the analyst recalculates the rest of the day's volume with the intraday adjustment and tells the Workforce Planner.
4. **Use open time first.** Ask Team Leaders to end coaching, training and meetings on the shorter-notice list, in the order the Real-Time Lead sets.
5. **Move agents between queues.** The analyst moves cross-skilled agents from a queue above target to one below it in Chorus, within the agents' certified skills only. Never move an agent into a queue they are not certified for.
6. **Adjust breaks and lunches.** Shift breaks by no more than 30 minutes from the schedule to match the peak, avoiding changes that breach the collective agreement.
7. **Call for overtime or time off.** The Real-Time Lead may offer voluntary overtime or time off. The Contact Centre Manager approves anything outside the daily budget.
8. **Enable overflow.** If a queue's wait exceeds the overflow limit, turn on overflow routing to the designated partner queue or the outsourced partner, with the Real-Time Lead's approval, and record the time.
9. **Activate IVR messages.** For an outage, product issue or weather event, the analyst drafts a short recorded message for the IVR, and the Contact Centre Manager approves it before it plays. For a digital outage, coordinate with *Digital Channel Outage Communication*.
10. **Callback and self-service.** When waits are long, turn on the callback offer and the self-service prompt. Turn them off when the interval returns to target.
11. **Close the day.** At 22:00 ET the analyst publishes the day report: service level, abandonment, adherence, actions taken. Log every move in the intraday log.

## Controls

- Every queue move, overflow and message is time-stamped in the intraday log.
- Emergency IVR messages are approved by a manager and removed on a stated time.
- Agent skill certifications are checked in Chorus before moves.
- Weekly review by the Head of Contact Centre of days that missed the service level.

## Exceptions and escalation

If Chorus fails or the wallboard is unavailable, switch to the manual procedure in the *Chorus Disaster Recovery and Resilience Plan* and tell the Contact Centre Manager at once. A sustained miss of the service level for more than two hours is escalated to the Head of Contact Centre.

## Records

The intraday log, the day report and approved messages are retained under the *Records Management and Retention Policy*.

## Service levels and measures

- Service level and abandonment by interval against the targets in the parameter schedule.
- Schedule adherence and occupancy.
- Time from variance to action, reviewed monthly.

## Related documents

*Contact Centre Staffing*, *Call Quality Monitoring and Calibration*, *Digital Channel Outage Communication*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-04-14 | Added callback guidance | Head of Contact Centre |
| 2.0 | 2026-08-03 | Added overflow approval and IVR message rule | Head of Contact Centre |
