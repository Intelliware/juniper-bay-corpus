---
title: "Unusual Activity Investigation and STR Filing"
id: sop-unusual-activity-investigation
division: compliance
classification: "confidential:compliance"
doc_type: sop
owner: "Chief Anti-Money Laundering Officer"
version: "2.5"
effective: 2026-07-13
review: 2027-07-13
summary: "The Financial Intelligence Unit playbook for triaging alerts, investigating cases, deciding on reasonable grounds to suspect, filing a suspicious transaction report and restricting or exiting accounts, with its timing thresholds."
systems: [undertow, kyc-hub]
policies: [aml-atf-policy, kyc-standard]
committees: [aml-committee]
refers_to: [transaction-monitoring-scoring, transaction-monitoring-scoring-parameters]
related: [aml-atf-policy-limits-schedule, compliance-financial-intelligence-unit-procedure, sop-client-risk-rating-and-edd, pcmltfa-compliance-mapping, sop-tm-threshold-tuning]
---

# Unusual Activity Investigation and STR Filing

## Purpose

This playbook tells the Financial Intelligence Unit (FIU) how to work an alert or an internal unusual activity report from triage to a filed suspicious transaction report (STR) or a documented decision not to file. It is confidential because it holds the timing thresholds that govern the unit's work. Alert scoring thresholds are in the *Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule*.

## Scope

All alerts generated in Undertow, all internal unusual activity reports from staff, and referrals from fraud, sanctions and the first line, for every entity that reports through the FIU. Terrorist and listed person property are handled under *Terrorist and Listed Person Property Freezing*.

## Roles

| Role | Responsibility |
|---|---|
| Level 1 analyst | Reviews alerts and closes or escalates them |
| Level 2 investigator | Investigates cases and recommends |
| Head of the FIU | Reviews every recommendation and monitors ageing |
| Chief Anti-Money Laundering Officer (CAMLO) or named delegate | Decides whether to file and whether to exit |
| Regulatory Reporting analyst | Writes and files the report |
| AML Lead (first line) | Provides documents and acts on restrictions |

## Timing thresholds

| Measure | Threshold |
|---|---|
| Level 1 review of an alert | 9 business days from alert generation |
| Quality assurance of auto-closed alerts | 4.7 percent sampled by a second analyst each month |
| Case ageing warning to the Head of the FIU | 21 calendar days after the case is opened |
| Case decision by the CAMLO or delegate | 27 calendar days after the case is opened |
| STR submission after a decision to file | the fourth business day |
| Priority case: STR submission after a decision to file | 36 hours |
| First-line response to an information request | 66 hours |
| Repeat filing review | a third STR on one client in any rolling 19 months |

## Procedure

1. The Level 1 analyst opens the alert in Undertow and reviews it against the Mariner KYC profile, expected activity and the last 12 months of transactions.
2. If the activity is explained, the analyst closes the alert with a rationale within 9 business days of generation. If not, the analyst escalates it to a case.
3. An alert on a client with a prior STR, a politically exposed person, or any indicator of terrorist financing is not eligible for auto-closure and is treated as a priority case, triaged on the day it is raised.
4. The Head of the FIU assigns the case to a Level 2 investigator, who links all open alerts, internal reports and screening dispositions.
5. The investigator reviews the account history, counterparties, sources of funds and the client's profile, and makes requests to the AML Lead, who must answer within 66 hours.
6. The investigator never contacts the client about the investigation and never records the investigation in client-visible notes.
7. At 21 calendar days after opening, Undertow alerts the Head of the FIU, who reviews progress and may add resources.
8. The investigator records the facts, the indicators and a recommendation on whether there are reasonable grounds to suspect that the transactions or attempted transactions are related to the commission or attempted commission of money laundering, terrorist activity financing or sanctions evasion. No dollar threshold applies.
9. The Head of the FIU reviews the recommendation and sends it to the CAMLO or a named delegate in time for a decision within 27 calendar days of opening the case.
10. The decision and its reasons are recorded in Undertow, including a decision not to file. A decision not to file receives a second review by the Head of the FIU.
11. The Regulatory Reporting analyst drafts the narrative covering who, what, when, where and why, and a second analyst checks it. The STR is submitted as soon as practicable, and in any event by the fourth business day after a decision to file; a priority case is submitted within 36 hours.
12. If a third STR is filed on one client in any rolling 19 months, the CAMLO reviews whether to restrict or exit the relationship, and records the decision.
13. The AML Lead executes restrictions or exits. Exit notices give no reason connected to the report.

## Controls

- Four-eyes review of every STR before submission.
- Monthly sample of closed alerts and cases re-performed by the FIU quality assurance analyst.
- Case ageing report sent to the Head of the FIU each Monday.
- Prohibition on disclosure ("tipping off") reinforced by access limits in Undertow.

## Exceptions and escalation

An STR not submitted by the fourth business day after the decision goes to the CAMLO the next business day with a recovery date. A case that reaches 27 calendar days without a decision is reported to the AML/ATF Oversight Committee in its next pack. Delays caused by an unanswered request are escalated to the AML Lead's executive.

## Records

Case files, decisions and submission receipts are retained under the *Records Management and Retention Policy* and for at least the period required by the PCMLTFA, and are classified under the *Data Classification and Handling Standard*.

## Service levels and measures

Alerts reviewed within 9 business days; cases decided within 27 calendar days; STRs submitted within the thresholds above; quality assurance failure rate.

## Related documents

*Suspicious Transaction Report Preparation and Submission Procedure*; *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule*; *Transaction Monitoring Threshold Tuning*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2026-01-26 | Priority case definition added | Chief Anti-Money Laundering Officer |
| 2.5 | 2026-07-13 | Repeat filing review and ageing warning added | AML/ATF Oversight Committee |
