---
title: "Digital Channel Outage Communication"
id: sop-online-banking-outage-comms
division: digital
classification: internal
doc_type: sop
owner: "Head of Online Banking"
version: "1.5"
effective: 2026-09-14
review: 2027-09-14
summary: "How Digital Banking tells clients, contact centre agents and the public about an outage of Shorefront or Gull, from the status banner to client notifications and fee reversals."
systems: [webbank, gull, notify]
products: [online-banking, mobile-app]
policies: [incident-mgmt-standard, complaint-handling-policy, fair-treatment, digital-channel-standard]
related: [sop-major-incident-management, webbank-runbook, webbank-recovery-plan, notify-runbook, digital-online-banking-procedure]
---

# Digital Channel Outage Communication

## Purpose

When online banking or the mobile app stops working, clients need to know quickly what is wrong, what still works and when it will be fixed. This procedure sets out who speaks to clients, through which channel, in what order, and how clients are made whole if an outage costs them money.

## Scope

Outages and serious degradation of Shorefront and Gull that last or are expected to last long enough to affect clients' ability to bank. Technical response is in *Major Incident Management*, and planned maintenance notices follow the change calendar. Card and payment network outages are communicated by their own owners, with this procedure used for the digital channel message.

## Roles

| Role | Responsibility |
|---|---|
| Digital Incident Communications Lead | Drafts and publishes channel messages, coordinates the other roles |
| Incident Manager | Owns the incident and provides facts and updates |
| Head of Online Banking | Approves the first public statement and decides on fee reversals |
| Social Media Manager | Posts on public social channels and replies to clients |
| Contact Centre Duty Manager | Briefs agents and adjusts IVR messages |
| Corporate Communications | Approves media statements |
| Compliance (Consumer Protection) | Consulted on regulatory notifications and reversal wording |
| Signal Flag Operator | Sends push, SMS and email notifications |

## Trigger and frequency

The procedure starts when the Incident Manager declares a major incident affecting Shorefront or Gull, or when error rates on sign-in or payments stay above the incident threshold in the *Shorefront Operations Runbook* or *Gull Operations Runbook*. If an outage reaches the recovery time objective for the affected platform, as set in its recovery plan (*Shorefront Disaster Recovery and Resilience Plan* or *Gull Disaster Recovery and Resilience Plan*), the Incident Manager treats it as a breach and informs the Head of Online Banking at once.

## Before you start

The Digital Incident Communications Lead needs access to the status banner tool, the Signal Flag console and the approved message templates in the incident communications library.

## Procedure

1. **Join the incident bridge.** On a declared incident, the Digital Incident Communications Lead joins within 10 minutes and agrees with the Incident Manager what is known, what is not, and when the next update is due.
2. **Publish the status banner.** Within 20 minutes of declaration, publish a status banner on the public sign-in page and the Bank's website, and show an in-app notice where the app can still open. Use the template that says what is affected, that funds are safe, and when the next update will come.
3. **Brief the contact centre.** The Contact Centre Duty Manager receives the same text and issues a short script. Agents are told what to say, what workarounds exist (ATMs, branches, e-Transfer by phone) and when to escalate. The IVR message is changed if wait times are likely to rise.
4. **Post publicly.** The Social Media Manager posts the first message within 30 minutes of declaration using the approved wording, replies to client questions with the same facts, and avoids speculation about cause.
5. **Approve the first statement.** The Head of Online Banking approves the first public statement before it goes out; if the Head is unreachable within 15 minutes, the Digital Incident Communications Lead may publish the template unchanged.
6. **Update on a schedule.** Update the banner, social channels and scripts at each promised time, even if there is nothing new, stating the next update time.
7. **Notify affected clients.** If the outage lasts beyond the first hour or affects bill payments, transfers or scheduled payments, the Signal Flag Operator sends a push or SMS notice to clients with a recent session, once only, with the status page link. Do not send marketing during an incident.
8. **Announce recovery.** When the Incident Manager confirms service restored and stable, update the banner to resolved, post the all clear, tell the contact centre, and notify clients who received an earlier message.
9. **Identify client impact.** After recovery, the Head of Online Banking asks the Incident Manager for the list of failed or delayed payments, late fees and missed transfers that may have resulted from the outage.
10. **Reverse fees and charges.** The Head of Online Banking approves a reversal of fees, interest or charges that the Bank can show were caused by the outage. Account Services posts the reversal and Signal Flag tells the client. A client who claims other loss is referred to *Complaint Handling and Escalation*.
11. **Close.** Record the timeline of messages and the actions taken in the incident record, and give input to the post-incident review.

## Controls

- Only approved templates are used for the first statement.
- Each message is time-stamped and logged in the incident record.
- Fee reversals are made by a second person and reported to the Head of Online Banking weekly.
- Messages never give technical detail that could help an attacker or blame a third party.

## Exceptions and escalation

If the outage might involve a cyber incident or a data breach, Corporate Communications and the Chief Information Security Officer decide what is said, and the *Technology and Cyber Incident Management Standard* applies. If clients report losses that are not linked to the outage, the contact centre routes them to the normal process. If media interest appears, Corporate Communications takes the lead.

## Records

Messages, timings, notification lists and reversal files are kept in the incident record under the *Records Management and Retention Policy*.

## Service levels and measures

- Status banner within 20 minutes of declaration.
- First social post within 30 minutes.
- Contact centre briefed before the first wave of calls.
- Reversals posted within five business days of approval.

## Related documents

*Major Incident Management*; *Shorefront Operations Runbook*; *Shorefront Disaster Recovery and Resilience Plan*; *Signal Flag Operations Runbook*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-03-24 | First issue | Head of Online Banking |
| 1.3 | 2026-01-26 | In-app notice and social posting times added | Head of Online Banking |
| 1.5 | 2026-09-14 | Fee reversal approval path clarified | Head of Online Banking |
