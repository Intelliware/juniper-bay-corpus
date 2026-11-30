---
title: "Creditor Insurance: Monthly Premium and Discharge Reconciliation Procedure"
id: insurance-creditor-insurance-procedure
division: insurance
classification: internal
doc_type: procedure
owner: "Head of Creditor Insurance"
version: "2.0"
effective: 2026-10-05
review: 2027-10-05
summary: "How Premium Operations reconciles creditor insurance premiums and discharge events between Creditor Link and the mortgage, loan and card systems each month."
systems: [creditor-link, mooring-servicing, keelson, cardinal, claimsdesk]
products: [creditor-mortgage, creditor-loc, card-balance-protection]
policies: [insurance-distribution, fair-treatment, records-retention]
refers_to: [creditor-insurance-fair-treatment-review-charter]
related: [insurance-creditor-insurance-overview, creditor-insurance-fair-treatment-review-charter, creditor-link-system-overview, creditor-mortgage-operating-guide]
---

# Creditor Insurance: Monthly Premium and Discharge Reconciliation Procedure

## Purpose

This procedure ensures that a customer is charged creditor insurance premium only while coverage is in force. It was introduced permanently after the Creditor Insurance Fair Treatment Review and replaces the interim reconciliation used in 2026. Premium Operations runs it in the first week of every month.

## Scope

All enrolled mortgages (Mooring Servicing), personal loans and lines of credit (Keelson) and personal credit cards (Cardinal).

## Roles

| Role | Responsibility |
|---|---|
| Premium Operations analyst | Runs the reconciliation and works exceptions |
| Premium Operations team lead | Reviews results, signs off the month |
| Head of Creditor Insurance | Receives the monthly report; escalates thresholds |
| Application Engineering support | Fixes feed and interface faults |
| Operational Risk | Samples the control quarterly |

## Steps

1. **Receive feeds.** By working day 3, confirm Creditor Link has received the month-end files from Mooring Servicing, Keelson and Cardinal. A missing feed is an incident under the Technology and Cyber Incident Management Standard.
2. **Match premiums to coverage.** Creditor Link compares premium billed per certificate with premium collected in the servicing system. Differences are listed as exceptions.
3. **Match discharge events.** For every account that was repaid, refinanced, transferred or closed in the month, confirm Creditor Link ended coverage on the same date. Any certificate still in force is an exception.
4. **Check rejected records.** Count records rejected by Creditor Link's validation and group them by cause. The escalation threshold for the rejection rate is set by the Insurance Risk and Conduct Committee; breach means notifying the Head of Creditor Insurance within five business days.
5. **Work exceptions.** The analyst corrects the certificate or raises a ticket. If a customer paid premium after coverage should have ended, calculate the refund with interest and submit it for approval by the team lead.
6. **Notify the customer.** Send the refund letter drafted from the approved template; record it against the certificate.
7. **Sign off.** The team lead confirms that exceptions have been closed or aged, and files the report.
8. **Report.** Send the summary to the Head of Creditor Insurance and Insurance Distribution Compliance.

## Records

Keep the reconciliation file, exception list, refund approvals and customer letters under the Records Management and Retention Policy. Records are stored in Creditor Link's reporting area and the Insurance records library.

## Controls

- A second person approves every refund above the team lead's delegated limit.
- Operational Risk samples the reconciliation each quarter.
- Month sign-off cannot be backdated; late fixes go in the next month with a note.

## Related documents

See *Mortgage Protection Insurance: Staff Operating Guide* for frontline handling of cancellations and *Creditor Link System Overview* for the interfaces.
