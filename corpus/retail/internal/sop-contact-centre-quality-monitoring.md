---
title: "Call Quality Monitoring and Calibration"
id: sop-contact-centre-quality-monitoring
division: retail
classification: internal
doc_type: sop
owner: "Head of Contact Centre"
version: "2.0"
effective: 2026-05-04
review: 2027-05-04
summary: "How Quality Analysts sample recorded calls in Chorus, score them, calibrate with team leaders, coach agents and raise fair-treatment flags."
systems: [chorus, lighthouse]
products: [everyday-chequing, credit-card]
policies: [fair-treatment, complaint-handling-policy, privacy-policy]
refers_to: [contact-centre-staffing, contact-centre-staffing-parameters]
related: [retail-contact-centre-procedure, sop-contact-centre-intraday-management, sop-vulnerable-client-and-financial-abuse, chorus-runbook]
---

# Call Quality Monitoring and Calibration

## Purpose

This procedure sets out how the Contact Centre checks that clients are served accurately, fairly and in line with the Bank's conduct expectations. It describes how calls are sampled, scored, calibrated, coached and escalated when a call shows a risk to a client.

## Scope

In scope: recorded inbound and outbound calls handled by agents on the Chorus agent desktop, for personal banking, cards and lending servicing queues, including the French-language and accessibility queues. Out of scope: collections calls, which follow the quality rules in *Early-Stage Collections Contact*, and fraud-line calls reviewed by Fraud Operations.

## Roles

| Role | Responsibility |
|---|---|
| Quality Analyst | Samples calls, scores them, prepares calibration packs |
| Team Leader | Delivers coaching, agrees development plans, attends calibration |
| Quality Lead | Chairs calibration, owns the scoring form, signs off monthly results |
| Head of Contact Centre | Approves form changes, receives the monthly quality pack |
| Compliance (Consumer Protection) | Consulted on fair-treatment flags and form wording |
| Privacy Office | Consulted when a recording contains an apparent privacy breach |

## Trigger and frequency

Sampling runs weekly, with the sample drawn each Monday by 10:00 ET for the previous week. Calibration sessions are held every second Thursday. The monthly quality pack is issued on the fifth business day.

## Before you start

You need the Quality Analyst role in Chorus, read access to the Lighthouse interaction history for the sampled calls, and the current scoring form. Recordings are played only on a managed workstation; they are never downloaded.

## Procedure

1. **Draw the sample.** The Quality Analyst uses the Chorus quality module to draw a random sample per agent, weighted so that new agents (under six months) and agents on a development plan are sampled more often. The sample size per agent comes from the Contact Centre quality plan, which depends on the workforce volumes in *Contact Centre Workforce Forecast and Staffing*.
2. **Add targeted calls.** Add calls flagged by Chorus speech analytics for escalation language, long silence or repeated transfers, and calls tied to open complaints in Lighthouse. Mark them as targeted so they are not counted in the random average.
3. **Score each call.** Score against the form in four groups: identity verification and privacy, accuracy and disclosure, fair treatment and tone, and resolution. A failure in identity verification or a material disclosure error is a critical error and sets the call score to fail whatever else was done well.
4. **Record evidence.** For every critical error and every score below the standard, write the time stamp and a one-sentence reason in the form, so that the agent and Team Leader can find the moment.
5. **Raise fair-treatment flags.** If a call shows a possible vulnerable client, pressure selling, a refused complaint or a missed accessibility request, the analyst tags it Fair Treatment in Chorus and emails the Quality Lead the same day. The Quality Lead decides within one business day whether to refer it to Compliance or to the process in *Vulnerable Clients and Suspected Financial Abuse*.
6. **Release results to Team Leaders.** By Wednesday noon, the analyst releases scored calls to the Team Leader. The agent sees the result only in the coaching conversation.
7. **Coach.** The Team Leader holds a coaching session within five business days of release for any critical error and within ten business days for other development points, and records the agreed action in the Chorus coaching log.
8. **Calibrate.** Before each calibration session, the Quality Lead picks five calls. Analysts and two Team Leaders score them independently. At the session, differences of more than one scoring band on any question are discussed and the agreed reading is added to the scoring guide.
9. **Re-score check.** The Quality Lead re-scores a random tenth of each analyst's calls each month. If an analyst's results differ from the Quality Lead's on a repeated pattern, the analyst repeats calibration before scoring further calls.
10. **Publish the monthly pack.** The Quality Lead issues trends by queue, critical-error categories, coaching completion and fair-treatment flags to the Head of Contact Centre.

## Controls

- Analysts never score calls from agents on their own team or who report to them in the past twelve months.
- Calibration notes are kept and the scoring guide is versioned.
- Access to recordings is logged in Chorus and reviewed quarterly by the Quality Lead.
- Quality scores are not used alone for pay or disciplinary decisions; people leaders must consider context.

## Exceptions and escalation

A recording that cannot be played or is missing is reported to the Chorus support team the same day and replaced from the sample. A call that reveals suspected fraud is sent to Fraud Operations immediately by the Quality Lead. A call that reveals an apparent privacy breach goes to the Privacy Office within one business day. Disagreement over a score is raised by the agent to the Quality Lead, who answers in five business days; further disputes go to the Head of Contact Centre.

## Records

Scored forms, coaching logs and calibration notes are kept under the *Records Management and Retention Policy*. Call recordings follow the retention period set for the line of business.

## Service levels and measures

- Sample drawn and scored within five business days of the draw.
- Coaching held within the timelines in step 7, reported as a percentage.
- Calibration variance, critical-error rate and fair-treatment flag volume are reported monthly.

## Related documents

*Contact Centre Workforce Forecast and Staffing*; *Contact Centre Intraday Management*; *Vulnerable Clients and Suspected Financial Abuse*; *Fair Treatment of Customers and Vulnerable Clients Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-02-10 | First issue | Head of Contact Centre |
| 1.4 | 2025-11-17 | Added targeted sample and fair-treatment flag | Head of Contact Centre |
| 2.0 | 2026-05-04 | Calibration cadence moved to fortnightly; re-score check added | Head of Contact Centre |
