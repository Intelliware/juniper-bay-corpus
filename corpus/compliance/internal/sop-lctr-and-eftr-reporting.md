---
title: "Large Cash and Electronic Funds Transfer Reporting"
id: sop-lctr-and-eftr-reporting
division: compliance
classification: internal
doc_type: sop
owner: "Chief Anti-Money Laundering Officer"
version: "3.2"
effective: 2026-05-11
review: 2027-05-11
summary: "How the bank extracts, aggregates, checks and files large cash transaction reports and international electronic funds transfer reports with FINTRAC, and corrects rejected reports."
systems: [undertow, teller-one, current]
policies: [aml-atf-policy, kyc-standard]
refers_to: [fintrac-reporting-aggregation]
related: [aml-atf-policy, pcmltfa-compliance-mapping, compliance-anti-money-laundering-and-anti-terrorist-financing-procedure, sop-unusual-activity-investigation, kyc-standard]
---

# Large Cash and Electronic Funds Transfer Reporting

## Purpose

This procedure explains how Regulatory Reporting in the AML/ATF unit makes sure every large cash transaction and every international electronic funds transfer that must be reported to FINTRAC is reported completely, accurately and on time.

## Scope

Cash received at branches (Teller One), through business deposit services and from cash-in-transit partners, and international electronic funds transfers of CAD 10,000 or more sent or received through Current. Domestic transfers, and cash paid out, are not reportable under these two report types. Suspicious transactions are handled under the *Unusual Activity Investigation and STR Filing* procedure.

## Roles

| Role | Responsibility |
|---|---|
| Regulatory Reporting analyst | Runs the extracts, reviews exceptions and files the reports |
| Regulatory Reporting team lead | Second review, approves corrections and manages rejected reports |
| Branch and Operations managers | Fix missing client or third party information on request |
| Data steward, Undertow | Maintains the extract rules and the aggregation window |
| Chief Anti-Money Laundering Officer | Accountable; informed of any late report |

## Trigger and frequency

The extracts run every day, shortly after the end-of-day cut-off in Teller One and Current. A large cash transaction report is due within 15 calendar days of the transaction. An electronic funds transfer report is due within five working days. Internal filing targets are tighter so that rejects can be fixed within the deadline.

## Before you start

You need Undertow filing access, the current aggregation window setting and the daily Bank of Canada rate table. The bank applies the 24-hour rule within a fixed window documented in the *FINTRAC Report Aggregation and the 24-Hour Rule* methodology.

## Procedure

1. The analyst confirms that the overnight extracts from Teller One and Current loaded in Undertow and that record counts match the source control totals.
2. Undertow aggregates cash receipts of CAD 10,000 or more, single or in total over 24 consecutive hours, by or on behalf of the same person or entity. Foreign currency amounts are converted at the rate for the prior business day.
3. The analyst reviews each candidate report for the required fields: client identity, account, the other party, the source of the cash, the reason for the transaction and, where the cash is received on behalf of someone else, the third party details.
4. Missing information is sent to the branch or operations manager through the Undertow task queue. The manager replies by the end of the next business day.
5. The analyst checks completeness the other way: counts of cash deposit, night depository and cash-in-transit lines in Teller One are reconciled to reportable and non-reportable decisions in Undertow.
6. The analyst reviews the international transfer candidates from Current in the same way, confirming the initiating client or final recipient, the amount and currency, and the intermediary and beneficiary details.
7. The team lead reviews a sample of each day's batch and all reports with manual changes, then approves the batch in Undertow.
8. The analyst files the approved reports electronically with FINTRAC and stores the acknowledgement against each report.
9. If FINTRAC rejects a report, the analyst fixes the cause the same day, files a correction where the original was accepted in error, and records the reject reason code.
10. If an error is found after filing, the team lead decides whether the report must be corrected or replaced, and the correction is filed promptly. The date of discovery is recorded.
11. Each week the analyst reports filed volumes, rejects and the oldest unfiled items to the team lead. Anything within five calendar days of its deadline is escalated that day.

## Controls

- Extract control totals reconciled daily (detective, automated).
- Second review of all reports changed manually (preventive, manual).
- Monthly test of a sample of branch cash transactions to confirm they were aggregated correctly.
- Access to filing restricted to named Regulatory Reporting staff.

## Exceptions and escalation

If an extract fails, the analyst informs the team lead at once and the data steward fixes the load; reports are produced from the next successful run, with the late items marked. A potential missed deadline is escalated to the Chief Anti-Money Laundering Officer, who decides on voluntary disclosure to FINTRAC. Clients are never told that a report was made.

## Records

Reports, acknowledgements and supporting data are retained for at least the period required by the PCMLTFA, and under the *Records Management and Retention Policy*.

## Service levels and measures

Percentage filed within the internal target; reject rate; number of late reports; number of corrections.

## Related documents

*FINTRAC Report Aggregation and the 24-Hour Rule*; *Enterprise AML/ATF and Sanctions Policy*; *PCMLTFA Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.1 | 2025-11-17 | Reject handling clarified | Chief Anti-Money Laundering Officer |
| 3.2 | 2026-05-11 | Current added as an international transfer source | Chief Anti-Money Laundering Officer |
