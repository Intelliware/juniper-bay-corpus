---
title: "Month-End Close and Consolidation: Operating Procedure"
id: finance-financial-reporting-procedure
division: finance
classification: internal
doc_type: procedure
owner: "Head of Financial Reporting"
version: "3.1"
effective: 2026-04-06
review: 2027-04-06
summary: "The steps, owners, controls and records for the monthly close and consolidation of Juniper Bay's books in Anchor and Ledgerline."
systems: [anchor, ledgerline, ifrs9-engine, tax-engine, tributary]
policies: [accounting-policy-manual, signing-authorities]
related: [finance-financial-reporting-overview, faster-close-charter, accounting-policy-manual, expense-policy-limits-schedule, treasury-capital-management-procedure]
---

# Month-End Close and Consolidation: Operating Procedure

## Purpose and scope

This procedure describes how Financial Reporting closes the books each month and consolidates the results of the bank and its legal entities. It applies to all entities that post to Anchor. The close runs to a calendar published in Ledgerline by the Head of General Ledger and Consolidation each quarter; targets for how long the close takes are held in the confidential *Finance Strategy FY2027* and the *Faster Close* programme documents.

## Before the close

1. **Publish the calendar.** The calendar names each task, its owner and its time, and is issued at least ten business days before month end.
2. **Freeze mappings.** Chart of accounts and mapping changes are frozen five business days before month end. Exceptions need approval from the Head of Financial Reporting.
3. **Confirm cut-off.** Sub-ledger Accounting confirms that Tidewater, Keelson, Cardinal, Current and Ballast interfaces have posted through the last day of the month.

## Close steps

| Step | Owner | Control |
|---|---|---|
| 1. Sub-ledger cut-off and interface completeness | Sub-ledger Accounting | Record counts and control totals agree between the source system and Anchor |
| 2. Accruals and prepayments | Sub-ledger Accounting, business finance partners | Accruals above the materiality set by the Head of Financial Reporting are supported and approved |
| 3. Expected credit loss entry | Accounting Policy and General Ledger | The entry from Provision is reviewed against the prior month and approved before posting |
| 4. Tax provision entry | Tax | Tax Desk provision agreed to the ledger |
| 5. Reconciliations | Account owners | Balance sheet accounts are reconciled and certified in Anchor; exceptions are escalated |
| 6. Manual journals | Preparers and approvers | Journals are approved in Anchor by someone other than the preparer, within their authority under the *Signing and Approval Authorities Policy* |
| 7. Intercompany matching and elimination | General Ledger and Consolidation | Differences between entities are cleared before consolidation |
| 8. Consolidation | General Ledger and Consolidation | Ledgerline consolidation run reviewed against Anchor totals |
| 9. Flux analysis | External Reporting, finance partners | Movements above set thresholds are explained in writing |
| 10. Sign-off | Head of Financial Reporting | The close checklist is signed and the ledger locked |

## Review and escalation

If a step is late, the owner tells the Head of General Ledger and Consolidation immediately. A late step that threatens the calendar is escalated to the Head of Financial Reporting and, if it affects a regulatory filing, to the Head of Regulatory Reporting the same day. Late changes after lock require a re-open request approved by the Head of Financial Reporting and logged.

## After the close

Ledgerline loads the locked results to Tributary for management reporting, and to Regulatory Reporting for returns. Financial Planning and Analysis uses the same data for performance reporting. Account reconciliations and the close checklist are retained for the period in the *Records Management and Retention Policy*.

## Controls and records

- **Segregation of duties** between preparers and approvers is enforced by Anchor roles, reviewed quarterly.
- **Journal evidence:** every manual journal has a description, supporting document and approver in Anchor.
- **Quarterly attestation** by account owners feeds the sub-certification return for the Disclosure Committee.
- **Records:** the close checklist, reconciliations, flux analyses and journal approvals are the audit trail for the external auditor.
