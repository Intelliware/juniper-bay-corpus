---
title: "OSFI Return Preparation, Review and Filing: Operating Procedure"
id: finance-regulatory-reporting-procedure
division: finance
classification: internal
doc_type: procedure
owner: "Head of Regulatory Reporting"
version: "2.4"
effective: 2026-05-04
review: 2027-05-04
summary: "The steps, owners, controls and records for preparing, reviewing and filing periodic regulatory returns, and for handling resubmissions."
systems: [ledgerline, anchor, tributary, capital-calc, keystone-alm, meridian-risk, helm-iam]
policies: [regulatory-compliance-mgmt, data-governance-policy]
related: [finance-regulatory-reporting-overview, treasury-capital-management-procedure, osfi-car-compliance-mapping, osfi-lar-compliance-mapping, finance-financial-reporting-procedure]
---

# OSFI Return Preparation, Review and Filing: Operating Procedure

## Purpose and scope

This procedure describes how Regulatory Reporting prepares, reviews and files periodic returns to OSFI, and the related statistical returns to other authorities, and how it handles an error found after filing. It does not describe the calculation of capital or liquidity ratios, which Corporate Treasury performs; see the *Capital Management: Operating Procedure*.

## Roles

| Role | Responsibility |
|---|---|
| Return preparer | Assembles data, completes the return, documents judgments |
| Return reviewer | Independent first-level review against the ledger and prior period |
| Head of the reporting team | Second-level review and approval |
| Head of Regulatory Reporting | Final sign-off and regulator contact |
| Compliance | Reviews the calendar and is told of any resubmission |

## Steps

1. **Confirm the calendar.** At the start of each month the preparer checks the filing calendar for returns due in the period, including any template changes. New templates must have a completed impact assessment.
2. **Wait for the close.** Data for a period-end return is taken only after Financial Reporting has locked the ledger for the month. Early drafts may be prepared from a pre-close extract but are refreshed after lock.
3. **Collect inputs.** Pull balances from Ledgerline, capital measures from Plimsoll, liquidity measures from Keystone and exposure data from Meridian, using the datasets in Tributary where available. Record the extract time and version of each input.
4. **Complete the return.** Apply the template mappings. Where a field needs judgment, the preparer records the basis in the return file.
5. **Reconcile.** Reconcile the return totals to the ledger and to the source systems. Differences above the unit's tolerance are explained in writing before review.
6. **Analyse movements.** Compare each material line to the prior period and to the same period in the prior year. Large movements are explained.
7. **First-level review.** The reviewer checks mappings, reconciliations and movements and signs in Ledgerline.
8. **Second-level review.** The head of the reporting team checks the return, confirms the file version matches the reconciled version and approves.
9. **Final sign-off and filing.** The Head of Regulatory Reporting signs off and a named filer submits through the regulator's portal. The submission receipt is stored with the return.
10. **Post-filing check.** Within two business days the preparer confirms the portal shows the return as accepted and that any regulator validation messages are cleared.

## Handling an error after filing

1. Whoever finds the error tells the Head of Regulatory Reporting immediately.
2. The head of the reporting team assesses the size, the cause and whether the error changes a reported ratio.
3. The Head of Regulatory Reporting decides whether to resubmit, usually within one business day, and tells the Chief Financial Officer and Compliance.
4. The corrected return follows the same review and sign-off steps; the root cause is logged in the resubmission log.
5. Resubmissions are reported to the Disclosure Committee each quarter.

## Controls and records

- **File version control:** the filed file must match the reviewed file; the version is checked at filing.
- **Source system changes:** a monthly review of changes in source systems and feeds that could affect returns.
- **Independent review:** returns are reviewed by someone who did not prepare them.
- **Access:** portal credentials are held in Helm and reviewed quarterly.
- **Records:** the return, working papers, reconciliations, approvals and the receipt are retained under the *Records Management and Retention Policy*.
