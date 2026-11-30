---
title: "Charge-Off and Collection Agency Placement"
id: sop-charge-off-and-agency-placement
division: retail
classification: internal
doc_type: sop
owner: "Head of Collections and Recoveries"
version: "2.2"
effective: 2026-07-06
review: 2027-07-06
summary: "How delinquent retail accounts are charged off by product, booked in Anchor, placed with collection agencies and managed through recoveries, bankruptcy and consumer proposals."
systems: [salvage, anchor]
products: [credit-card, personal-loan, personal-loc, overdraft-protection, auto-loan]
policies: [retail-credit-policy, accounting-policy-manual, third-party-risk-policy]
refers_to: [collections-roll-rate-and-treatment, collections-roll-rate-and-treatment-parameters]
related: [sop-collections-early-stage, sop-hardship-arrangements, retail-collections-and-recoveries-procedure, third-party-risk-policy]
---

# Charge-Off and Collection Agency Placement

## Purpose

This procedure sets out how an account that is no longer expected to be collected through normal servicing is charged off, how it is placed with a collection agency, and how later recoveries, bankruptcies and consumer proposals are handled. It protects the accuracy of the ledger and the fair treatment of the client.

## Scope

Unsecured retail credit cards, personal loans, lines of credit and overdrafts. Secured lending, such as auto loans and mortgages, follows the secured recovery steps in the *Collections and Recoveries: External Collection Agency Placement and Recall Procedure*; the charge-off timing by product is set out in the *Collections Roll Rates and Treatment Strategy: Parameter Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Recoveries Analyst | Prepares the monthly charge-off file and agency placement |
| Recoveries Team Lead | Reviews exclusions and the file |
| Financial Controller, Retail | Approves the accounting entry |
| Vendor Management Analyst | Monitors agencies under the *Third-Party Risk Management Policy* |
| Insolvency Analyst | Handles bankruptcies and proposals |

## Trigger and frequency

Monthly, on the second business day after month end for accounts that have reached the charge-off point for their product.

## Procedure

1. **Select accounts.** Salvage selects accounts that have reached the product's charge-off point on the last day of the month. The Recoveries Analyst extracts the list.
2. **Remove exclusions.** Exclude accounts with an active hardship arrangement, a deceased holder, a consumer proposal or bankruptcy notice, a dispute in progress or a fraud flag. These follow their own streams.
3. **Review the file.** The Team Lead checks the count and balances against the prior month and investigates unusual movements.
4. **Approve the entry.** The Financial Controller, Retail approves the charge-off against the loan loss allowance. Anchor books the entry from the Salvage file; the ledger total must agree to the Salvage total before posting.
5. **Update the systems.** The product system marks the account charged off, stops interest accrual and statement production, and Salvage moves the account to the recovery queue.
6. **Report to the bureau.** Update the credit bureau status for each account in the next reporting cycle.
7. **Select the agency.** Placement uses only agencies on the approved panel. The analyst assigns accounts by the agency's recent performance and capacity, as set by the Recoveries Team Lead, and no agency receives more than its assigned share.
8. **Send the placement file.** A secure transfer sends only the data necessary: client name, contact details, balance, product, and the date of charge-off. The agency is told the allowed contact practices.
9. **Reconcile with the agency.** Agencies report monthly. The analyst reconciles payments received to Anchor and agency commission to the invoices.
10. **Manage recoveries.** Funds received are posted as recoveries against the charged-off balance in Salvage; a client is never asked to pay through any channel other than the approved ones.
11. **Handle insolvency.** On a notice of bankruptcy or consumer proposal, the Insolvency Analyst stops all collection, recalls the account from the agency within one business day, files the proof of claim and records the notice in Salvage.
12. **Recall or sell.** At the end of the agency period, accounts are recalled, extended, or approved by the Financial Controller for sale under the debt sale rules.

## Controls

- Maker-checker on the charge-off file and the placement file.
- Monthly reconciliation of Salvage, product systems and Anchor.
- Agencies are audited annually and sampled for call quality.
- Settlements below the authority levels set in the *Retail Credit Policy: Limits and Delegated Authorities Schedule* need approval.

## Exceptions and escalation

A charge-off found to be wrong is reversed through a correcting entry approved by the Financial Controller, never by deleting the original. A complaint about an agency is handled under *Complaint Handling*, and a repeated breach of conduct rules by an agency goes to the Head of Collections and Recoveries for suspension.

## Records

Files, approvals, agency reports and proofs of claim are retained under the *Records Management and Retention Policy*.

## Service levels and measures

- Charge-off posted by the fifth business day after month end.
- Placement files sent within three business days of charge-off.
- Net recovery rate by agency, reported quarterly.

## Related documents

*Early-Stage Collections Contact*, *Financial Hardship Arrangements*, *Third-Party Risk Management Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-12-01 | Added insolvency recall rule | Head of Collections and Recoveries |
| 2.2 | 2026-07-06 | Reconciliation and panel limits revised | Head of Collections and Recoveries |
