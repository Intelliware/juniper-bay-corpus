---
title: "FINTRAC Report Aggregation and the 24-Hour Rule"
id: fintrac-reporting-aggregation
division: compliance
classification: internal
doc_type: calculation-methodology
owner: "Chief Anti-Money Laundering Officer"
version: "2.6"
effective: 2026-04-01
review: 2027-04-01
summary: "How Juniper Bay decides when cash, virtual currency and international electronic funds transfers must be reported to FINTRAC, how transactions are aggregated under the 24-hour rule, and how report deadlines and records are calculated."
systems: [undertow, current, teller-one]
policies: [aml-atf-policy]
refers_to: [pcmltfa-compliance-mapping]
related: [sop-lctr-and-eftr-reporting, aml-atf-policy, pcmltfa-compliance-mapping, undertow-system-overview, sop-unusual-activity-investigation]
---

# FINTRAC Report Aggregation and the 24-Hour Rule

## Purpose and scope

This methodology explains how Juniper Bay decides when a transaction, or a group of transactions, must be reported to FINTRAC, and how the deadline and the retention date are calculated. It covers large cash transaction reports, large virtual currency transaction reports and international electronic funds transfer reports. It applies to branch cash handling in Teller One, wires and electronic funds transfers in Current, and the monitoring of both in Undertow. Every threshold in this document is set by law and is public; Juniper Bay has no internal parameter schedule for it. The *Large Cash and Electronic Funds Transfer Reporting* procedure shows how operations staff file the reports.

## Formula

```text
Step 1  CAD value:          Value (CAD) = amount in the original currency × exchange rate        (cash and EFT in foreign currency, virtual currency)
Step 2  Single transaction: report if Value ≥ CAD 10,000
Step 3  24-hour rule:       for transactions of the same type that are by or on behalf of the same person or entity, or for the same beneficiary,
                            Aggregate = Σ Value of transactions within any 24 consecutive hours;   report if Aggregate ≥ CAD 10,000
Step 4  Deadline:           Large cash transaction report:               15 calendar days after the transaction (the transaction that completes the 10,000)
                            Large virtual currency transaction report:   5 working days after the transaction
                            International EFT report:                    5 working days after the transaction
                            Terrorist property and listed person reports: immediately
                            Suspicious transaction report:               as soon as practicable once reasonable grounds to suspect are established
Step 5  Record retention:   Retain the report, records and supporting identification for at least 5 years from the date the record was created
```

Aggregation is done by transaction type. Cash received, virtual currency received, and international EFTs sent or received are counted separately and are not added together. Cash paid out is not a cash receipt and is not part of the large cash aggregation.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Value | CAD equivalent of a transaction | CAD | Teller One, Current |
| Window | 24 consecutive hours | Hours | Method |
| Aggregate | Sum of transactions of one type, by the same person or entity within a window | CAD | Undertow |
| Exchange rate | Bank of Canada rate in effect the business day before the transaction, or the rate actually used | Rate | Treasury rates feed |
| Working day | A weekday that is not a statutory holiday | Day | Banking calendar |

## Conventions

- Transactions are aggregated over a rolling 24 consecutive hours, not a calendar day. Undertow checks each new transaction against the previous 24 hours by timestamp, with the transaction time in Eastern Time.
- A transaction that has already been included in a filed report is not counted again. A later window starts with the next unreported transaction.
- Transactions by or on behalf of the same person include those on every account the client holds, those conducted by an agent, and transactions for the same beneficiary. Different clients with the same beneficiary aggregate on the beneficiary.
- The deadline is measured from the date of the transaction that brings the total to CAD 10,000 or more. The calendar-day deadline includes weekends and holidays; the working-day deadlines skip them.
- Amounts below the threshold are never rounded up. A transaction of CAD 9,999.99 is below the threshold on its own.
- Reports are filed even if the client behaves normally. A report does not replace a suspicious transaction report, and activity structured to avoid the thresholds is also considered for a suspicious transaction report.
- Records for client identification, the reports and supporting detail are retained under the *Records Management and Retention Policy*, which may require longer than the legal minimum.

## Worked example

Illustrative values.

A client deposits cash at a branch: CAD 4,150 on Monday 2026-03-09 at 09:10, CAD 3,900 at 11:45 the same day, and CAD 2,550 on Tuesday 2026-03-10 at 08:58. A fourth deposit of CAD 1,800 follows on Tuesday at 10:30.

1. The first two deposits total 8,050. The third arrives just under 24 hours after the first, inside the window, so the aggregate is 4,150 + 3,900 + 2,550 = CAD 10,600. A large cash transaction report is required.
2. The report is due 15 calendar days after Tuesday 2026-03-10: Wednesday 2026-03-25.
3. The fourth deposit is a new window, because the first three are already reported. It is CAD 1,800 and is not reportable on its own.

Separately, the client receives an international EFT of USD 7,300 on Wednesday 2026-03-11. At a rate of 1.3800, Value = CAD 10,074, which is above the threshold, so an international EFT report is required. The deadline is five working days later: Wednesday 2026-03-18. The cash and the EFT are not added together.

## Parameters

There are no calibrated parameters. The CAD 10,000 threshold, the 24-hour window, the deadlines and the five-year retention period are set by law. Where operations or Undertow use a tolerance, for example a pre-alert at a share of the threshold, it is a monitoring scenario and is held in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Chief Anti-Money Laundering Officer owns the method. Undertow runs the aggregation each day, and the Financial Intelligence Unit reconciles the reports it files to the cash and EFT populations monthly. Quality assurance samples filed reports for accuracy and on-time filing. Late or rejected reports are escalated to the Chief Anti-Money Laundering Officer and reported to the AML/ATF Oversight Committee. The effectiveness review every two years tests the aggregation logic. Changes to the logic go through the Change Advisory Board.

## Regulatory basis

The Proceeds of Crime (Money Laundering) and Terrorist Financing Act and the regulations made under it set the reporting thresholds, the 24-hour rule, the timelines and the record keeping. FINTRAC guidance explains how the rule is applied. FINTRAC can impose administrative monetary penalties for late or missing reports. This document is not legal or regulatory guidance.

## Related documents

*Large Cash and Electronic Funds Transfer Reporting*, *Enterprise AML/ATF and Sanctions Policy*, *Undertow System Overview*, *Unusual Activity Investigation and STR Filing*.
