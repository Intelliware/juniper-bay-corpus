---
title: "Operational Loss Event Capture"
id: sop-loss-event-capture
division: risk
classification: internal
doc_type: sop
owner: "Head of Operational Risk"
version: "3.0"
effective: 2026-06-01
review: 2027-06-01
summary: "How business lines report operational loss events, how Operational Risk classifies and validates them, and how they are reconciled to the ledger and to recoveries."
systems: [oprisk-grc, anchor]
policies: [operational-risk-framework]
committees: [orc]
refers_to: [operational-risk-capital, operational-risk-capital-parameters]
related: [operational-risk-framework, operational-risk-framework-limits-schedule, risk-operational-risk-procedure, sop-rcsa-cycle]
---

# Operational Loss Event Capture

## Purpose

To make sure every operational loss event above the reporting threshold is captured completely, classified consistently and tied to the general ledger, so that the loss history used for capital, scenario analysis and management reporting can be relied on.

## Scope

Gross losses, near misses and recoveries arising from internal fraud, external fraud, employment practices, clients and products, damage to assets, business disruption and execution errors. Credit and market losses are excluded, even where an operational error contributed to them, and are tagged for cross-reference only.

## Roles

| Role | Responsibility |
|---|---|
| Business risk coordinator | Reports the event and provides the first facts |
| Operational risk analyst (second line) | Validates, classifies and challenges the entry |
| Finance operations accountant | Confirms the ledger entry and posts recoveries |
| Head of Operational Risk | Approves exceptions and reports to the Operational Risk Committee |
| Business unit head | Owns the cause analysis and corrective actions |

## Trigger and frequency

An event is reported as soon as it is discovered. Entry in Bulwark is due within the number of business days set in the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule*. Reconciliation to the ledger is monthly, and the loss data is refreshed for capital each quarter.

## Procedure

1. The business risk coordinator opens a loss event in Bulwark, giving the date of occurrence, date of discovery, date of accounting, a short factual description and the business line.
2. The coordinator records the gross amount, or the best estimate when the amount is not yet known, and marks the entry provisional.
3. Bulwark checks the amount against the reporting threshold. Events below it are still logged if they are near misses or involve fraud, regulatory breach or a client.
4. The operational risk analyst reviews the entry within two business days for completeness and removes any personal information not needed for classification.
5. The analyst assigns the Basel event type and the sub-category, the business line and the risk driver, and links the event to the affected process and control in the risk library.
6. For a group of related losses with one cause, the analyst links them under one parent event so they are counted once in the capital dataset.
7. The Finance operations accountant matches the gross loss to a ledger account in Anchor and records the journal reference in Bulwark.
8. At each month end, the analyst runs the reconciliation of Bulwark losses to the designated loss accounts in Anchor. Differences are cleared or explained in writing.
9. When a recovery arrives from insurance, a counterparty or a third party, the accountant links it to the original event. A recovery is recognized only when it is received or virtually certain.
10. The analyst closes the entry once the amount is final and the cause analysis is complete, and sends the closed events to the quarterly capital data pull.
11. The Head of Operational Risk reports the quarter's events, trends and any late reports to the Operational Risk Committee.

## Controls

- Monthly reconciliation signed by the analyst and the accountant.
- Late-reported events tracked as a key risk indicator by business line.
- Quarterly sample testing of ledger accounts for unreported losses.
- Closed events cannot be edited without a reopen reason and approval.

## Exceptions and escalation

An event suspected of being internal fraud is referred at once to Corporate Security and Investigations, without waiting for classification. Events that look material go to the Head of Operational Risk the same day, who tells the Chief Risk Officer. A business line that repeatedly reports late is escalated to its business unit head and the Operational Risk Committee.

## Records

Event records, supporting evidence and reconciliations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Percentage of events reported within the due date; reconciliation breaks older than one month; share of events classified within two business days.

## Related documents

*Operational Risk Capital: Standardized Approach*; its parameter schedule; *Operational Risk Management Framework*; *Annual Risk and Control Self-Assessment*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.8 | 2025-06-02 | Near miss logging clarified | Head of Operational Risk |
| 3.0 | 2026-06-01 | Parent event linking and ledger reconciliation redesigned | Chief Risk Officer |
