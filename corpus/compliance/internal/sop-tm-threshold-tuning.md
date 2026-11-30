---
title: "Transaction Monitoring Threshold Tuning"
id: sop-tm-threshold-tuning
division: compliance
classification: internal
doc_type: sop
owner: "Chief Anti-Money Laundering Officer"
version: "2.3"
effective: 2026-04-06
review: 2027-04-06
summary: "How the annual tuning cycle for transaction monitoring scenarios tests above- and below-the-line, passes model risk review, obtains approval and records the change."
systems: [undertow, tributary]
policies: [aml-atf-policy, model-risk-policy]
committees: [aml-committee]
refers_to: [transaction-monitoring-scoring, transaction-monitoring-scoring-parameters]
related: [sop-unusual-activity-investigation, aml-atf-policy-limits-schedule, aml-committee-terms-of-reference, sop-model-validation, compliance-anti-money-laundering-and-anti-terrorist-financing-procedure]
---

# Transaction Monitoring Threshold Tuning

## Purpose

Monitoring scenarios that are too sensitive drown analysts in false alerts, and scenarios that are too loose miss real risk. This procedure explains the yearly cycle by which the bank tests its Undertow scenarios and adjusts their thresholds, and how any change is approved, released and recorded.

## Scope

Every transaction monitoring scenario in Undertow and the scoring rules around it, for all reporting entities. The current threshold values are confidential and are held in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule* and in the parameter schedule of the scoring methodology, not here.

## Roles

| Role | Responsibility |
|---|---|
| Monitoring analytics lead | Plans and runs the tuning cycle |
| Data analyst | Prepares data in Tributary and runs the tests |
| Financial Intelligence Unit quality assurance analyst | Reviews sampled results and the alert outcomes |
| Model Risk Management | Reviews methodology and test design |
| Head of Anti-Money Laundering and Anti-Terrorist Financing | Approves changes within the schedule's authority |
| AML/ATF Oversight Committee | Approves changes that need committee approval |

## Trigger and frequency

At least once each year for every scenario. Extra tuning is triggered by a new typology, a product or channel change, an examiner finding, a sustained rise or fall in alert volume or a change in alert conversion to cases.

## Procedure

1. The analytics lead publishes the tuning plan: the scenarios in scope, the hypotheses, the data period and the delivery dates.
2. The data analyst assembles a data set in Tributary of at least a year of transactions, alerts, case outcomes and filed reports, with account and client attributes from Mariner KYC.
3. The analyst reviews each scenario's performance: alerts generated, those closed at Level 1, those escalated to cases and those leading to a report.
4. Above-the-line testing: the analyst re-runs the scenario at alternative, more and less sensitive thresholds, and records how many alerts would be added or removed and how many of them would have led to a case.
5. Below-the-line testing: the analyst takes a sample of transactions below the current threshold and has the quality assurance analyst review them for activity that should have alerted.
6. The analyst also tests segmentation, so that thresholds fit the behaviour of each client segment, and tests that data feeds and lookups are complete.
7. The analytics lead proposes changes with the results, the expected effect on alert volume, analyst workload and risk coverage, and a statement of any risk that increases.
8. Model Risk Management reviews the test design, data quality and conclusions, and issues findings as required by the *Model Risk Management Policy*.
9. The Head of Anti-Money Laundering and Anti-Terrorist Financing approves proposals that fall within their authority. A change that needs the AML/ATF Oversight Committee, as the schedule defines, goes in the next committee pack.
10. After approval, the analytics lead raises a change request. The change is tested in the pre-production Undertow environment against the historical data and is released under the Technology Change Management Standard.
11. The analytics lead monitors alert volumes and case conversion for the first weeks after release and reports any difference from the forecast.
12. The analytics lead records the change, the evidence and the approvals in the tuning log, and updates the parameter schedule through its owner.

## Controls

- No threshold change without an approved change record and test evidence.
- Release by Technology, not by the analytics team.
- Annual reconciliation of the Undertow production configuration to the approved schedule.
- Tuning log reviewed by Internal Audit sampling.

## Exceptions and escalation

An urgent change, such as to close a gap identified by law enforcement or an examiner, can be approved by the Chief Anti-Money Laundering Officer and ratified by the committee at its next meeting. Failure to complete the annual cycle for any scenario is reported to the committee with a recovery plan.

## Records

Plans, data sets, test results, approvals and the tuning log are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Scenarios tuned within twelve months; alert volumes against forecast after change; findings from model review closed on time.

## Related documents

*Transaction Monitoring Scenarios and Alert Scoring*; its parameter schedule; *Unusual Activity Investigation and STR Filing*; *Model Validation and Approval*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-12-08 | Segmentation testing added | Chief Anti-Money Laundering Officer |
| 2.3 | 2026-04-06 | Post-release monitoring step | AML/ATF Oversight Committee |
