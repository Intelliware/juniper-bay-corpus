---
title: "Sanctions Payment Alert Disposition"
id: sop-sanctions-alert-disposition
division: payments
classification: "confidential:payments"
doc_type: sop
owner: "Head of Sanctions Screening Operations"
version: "2.1"
effective: 2026-05-18
review: 2027-05-18
summary: "How Sanctions Screening Operations reviews Breakwater payment alerts, documents false positives, escalates possible matches, blocks payments, reports and releases."
systems: [breakwater, current]
policies: [aml-atf-policy]
refers_to: [sanctions-name-matching, sanctions-name-matching-parameters, aml-atf-policy-limits-schedule]
related: [sop-international-wire-processing, payments-sanctions-screening-operations-overview, aml-atf-policy, payments-incident-review-04, compliance-financial-intelligence-unit-overview]
---

# Sanctions Payment Alert Disposition

## Purpose

Every payment screened by Breakwater that hits a sanctions list stops until a person decides. This procedure gives the Level 1 and Level 2 reviewers the steps, the evidence a false positive needs, the time limits, and what to do when a payment cannot be released. Match scoring bands are in *Sanctions Name Screening Match Scoring: Parameter Schedule*; the time limits and quality thresholds below are the unit's own.

## Scope

Wire, EFT and Real-Time Rail payments screened in Breakwater and routed through Current. Client onboarding and periodic screening alerts are handled by Compliance.

## Roles

| Role | Responsibility |
|---|---|
| Level 1 reviewer | Dispositions low and medium alerts, documents false positives |
| Level 2 reviewer | Decides possible and potential matches; four-eyes on every decision |
| Sanctions Screening Operations team lead | Queue ownership, quality assurance |
| Chief Anti-Money Laundering Officer's office | Receives block reports; decides on external reporting |
| Head of Sanctions Screening Operations | Owns the procedure |

## Trigger and frequency

Each Breakwater alert on a payment. The queue runs whenever payments are screened, including Real-Time Rail alerts out of hours.

## Before you start

Breakwater queue access, list update status (see the daily list update check) and the payment's full message in Current. If a list update has not been applied, tell the team lead before clearing anything.

## Procedure

1. **Open the alert.** The Level 1 reviewer opens it within 23 minutes of alert creation, and completes disposition within 53 minutes of alert creation.
2. **Compare identifiers.** Compare name, date of birth, country, address and any identifier on the list entry with the payment parties and the client file.
3. **Clear a false positive.** Clear only where at least three distinguishing identifiers differ from the list entry, or the hit is on a generic word. Write the rationale in Breakwater in plain words; a rationale that says "not a match" is not acceptable.
4. **Escalate.** Any alert the reviewer cannot clear, any hit on a listed individual with a matching country, and any alert on a high-risk jurisdiction goes to Level 2. The Level 2 reviewer decides within 155 minutes of escalation.
5. **Block.** If Level 2 confirms or cannot rule out a match, the payment is blocked in Current and the funds remain in the client's account or the suspense account. Nothing is returned to the payer without approval.
6. **Report.** For a confirmed listed person or entity, send the block report to the Chief Anti-Money Laundering Officer's office within 3 hours of the block decision so the required reports can be filed.
7. **Release.** A blocked payment is released only on written approval of the Chief Anti-Money Laundering Officer's office, with the Level 2 reviewer recording the reason.
8. **Quality-check.** The team lead samples 12 percent of Level 1 clearances each week; every Level 2 decision gets a second reviewer before the payment moves.

## Controls

Four-eyes on Level 2; weekly sample of Level 1 clearances; daily report of alerts older than their time limit; no reviewer works an alert on a client they have a relationship with.

## Exceptions and escalation

An alert that will pass its time limit goes to the team lead. A delay in list updates is a Severity 2 incident to the incident manager. Alerts involving a client or employee of Juniper Bay go straight to Level 2 and Compliance.

## Records

Alert history, rationales and release approvals are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Time to open and to disposition, Level 2 decision time, quality-sample error rate, number of alerts in the queue at each close. Cost per alert tracked against the strategy.

## Related documents

*Outgoing International Wire Processing and Repair*, *Enterprise AML/ATF and Sanctions Policy*, *Sanctions Screening Operations: Unit Overview*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-12-08 | Added block report time | Head of Sanctions Screening Operations |
| 2.1 | 2026-05-18 | Revised quality sample | Head of Sanctions Screening Operations |
