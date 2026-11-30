---
title: "OSFI Regulatory Return Preparation and Attestation"
id: sop-osfi-regulatory-returns
division: finance
classification: internal
doc_type: sop
owner: "Head of Financial Reporting"
version: "3.1"
effective: 2026-08-03
review: 2027-08-03
summary: "How Regulatory Reporting prepares the monthly and quarterly returns filed with OSFI, reconciles them to published results, reviews and attests them and submits them."
systems: [ledgerline]
policies: [accounting-policy-manual, disclosure-policy]
refers_to: [capital-ratio-calculation, capital-ratio-calculation-parameters, lcr-calculation, lcr-calculation-parameters]
related: [finance-regulatory-reporting-procedure, sop-month-end-close, osfi-car-compliance-mapping, osfi-lar-compliance-mapping, sop-earnings-release]
---

# OSFI Regulatory Return Preparation and Attestation

## Purpose

OSFI relies on the returns the bank files to supervise it. This procedure explains how Regulatory Reporting prepares each return from the ledger and risk data, checks it against what the bank has published, and obtains the right sign-offs before it is submitted.

## Scope

The returns filed through OSFI's regulatory reporting system, including the balance sheet and income statement returns, the capital adequacy and leverage returns, the liquidity returns, the large exposures return and the interest rate risk return. Public Pillar 3 disclosures use the same data but are covered by the earnings release process.

## Roles

| Role | Responsibility |
|---|---|
| Return preparer (Regulatory Reporting) | Assembles and prepares the return |
| Data providers (Treasury, Risk, Retail, Capital Markets) | Provide inputs and certify them |
| Return reviewer | Reviews the return independently |
| Head of Regulatory Reporting | Approves the return for attestation |
| Chief Financial Officer | Attests the return |
| Head of Financial Reporting | Owns the process and the reconciliation to published results |

## Trigger and frequency

Each return has a frequency and a due date in the return calendar maintained in Ledgerline: some monthly, some quarterly, some annual. Internal due dates are set a few working days earlier than the regulatory dates to leave time for fixes.

## Procedure

1. At the start of each year, the Head of Regulatory Reporting publishes the return calendar with internal and regulatory due dates, owners and reviewers. The calendar is updated when OSFI issues new return instructions.
2. Five working days before the due date, the preparer asks each data provider for the inputs that are not drawn from the ledger, such as risk-weighted assets, liquidity inflows and outflows and large exposures. The request lists the data, its source and its cut-off.
3. The preparer loads ledger balances for the period from Anchor into Ledgerline after the close is locked, and checks that they agree to the trial balance.
4. Data providers deliver inputs and certify that they are complete and approved by their own management. The preparer checks each input against the prior period.
5. The preparer applies the instructions for the return: mapping rules, definitions and calculation methods described in the *Regulatory Capital Ratio Calculation* and *Liquidity Coverage Ratio Calculation* methodologies.
6. The preparer runs the Ledgerline validation rules, including cross-return checks, and fixes any failures or documents why a flagged item is correct.
7. The preparer reconciles the return to published results: the quarterly report to shareholders, the supplementary information and any earlier return. Differences are explained in a reconciliation note.
8. The preparer writes a variance commentary comparing each key line with the last period and with expectations.
9. The return reviewer re-performs the key calculations, checks the commentary and the reconciliation, and signs the review.
10. The Head of Regulatory Reporting reviews the return and the open issues, and approves it for attestation.
11. The Chief Financial Officer reviews a summary of the return and the control evidence and signs the attestation. Where the Chief Financial Officer is absent, the named alternate under the *Signing and Approval Authorities Policy* signs.
12. The preparer submits the return through the regulator's reporting system by the internal due date, saves the acknowledgement and records any queries from OSFI.
13. If an error is found after submission, the Head of Regulatory Reporting decides whether to resubmit, tells the Chief Financial Officer and records the cause.

## Controls

- Validation rules passed or explained before review.
- Independent reviewer different from the preparer.
- Reconciliation to published results for every return that overlaps with public disclosure.
- Attestation supported by data provider certifications.

## Exceptions and escalation

A data provider that cannot deliver on time reports to the Head of Regulatory Reporting, who agrees an estimate method with the provider's executive and tells the Chief Financial Officer. Any risk of missing a regulatory due date is reported at once to the Chief Financial Officer, who decides whether to contact OSFI. Resubmissions are counted and reported to the Audit Committee.

## Records

Returns, workpapers, certifications and attestations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Returns filed by the internal due date; resubmissions; open validation items at review; queries from OSFI.

## Related documents

*Regulatory Capital Ratio Calculation: Parameter Schedule*; *Liquidity Coverage Ratio Calculation: Parameter Schedule*; *OSFI Return Preparation, Review and Filing: Operating Procedure*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.0 | 2026-02-23 | Data provider certification added | Head of Financial Reporting |
| 3.1 | 2026-08-03 | Resubmission reporting added | Chief Financial Officer |
