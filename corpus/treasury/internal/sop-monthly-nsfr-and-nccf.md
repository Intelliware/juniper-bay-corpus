---
title: "Monthly NSFR and NCCF Reporting"
id: sop-monthly-nsfr-and-nccf
division: treasury
classification: internal
doc_type: sop
owner: "Head of Liquidity Management"
version: "1.8"
effective: 2026-03-16
review: 2027-03-16
summary: "How Liquidity Management runs the net stable funding ratio and net cumulative cash flow each month, reconciles to the ledger, reviews results and submits the regulatory returns."
systems: [treasury-ops, ledgerline, keystone-alm]
policies: [liquidity-risk-policy]
refers_to: [nsfr-calculation, nsfr-calculation-parameters, liquidity-survival-horizon, liquidity-survival-horizon-parameters]
related: [sop-daily-lcr-production, liquidity-risk-policy, osfi-lar-compliance-mapping, treasury-liquidity-management-overview, alco-terms-of-reference]
---

# Monthly NSFR and NCCF Reporting

## Purpose

Two longer-horizon liquidity measures complement the daily LCR. The net stable funding ratio (NSFR) tests whether long-term assets are funded by stable sources, and the net cumulative cash flow (NCCF) shows how long the bank would survive on its cash flows and liquid assets. This procedure sets how the Liquidity Management team runs both each month, proves them to the ledger and delivers the regulatory returns.

## Scope

Consolidated and significant-currency NSFR and NCCF, prepared in Keystone from ledger balances in Ledgerline and cash flow data in Sounding Line. The regulatory NSFR return is filed quarterly, but the bank measures it monthly; the NCCF return is filed monthly.

## Roles

| Role | Responsibility |
|---|---|
| Liquidity reporting analyst | Loads data, runs the calculations, prepares the returns |
| Finance reporting analyst | Provides ledger balances and reconciliation |
| Liquidity reviewer | Reviews mappings, results and variances |
| Head of Liquidity Management | Signs results and submits returns |
| Liquidity and IRRBB Oversight analyst | Challenges methodology and mappings |

## Trigger and frequency

Monthly, after the Ledgerline month-end balances are final. Working days after month end are set in the regulatory reporting calendar.

## Before you start

Check that Ledgerline has closed the period and that the cash flow data in Sounding Line includes contractual maturities, committed facilities and behavioural assumptions approved by ALCO. Confirm the current mapping tables for available and required stable funding.

## Procedure

1. **Load data.** The analyst loads month-end balances from Ledgerline and cash flows from Sounding Line into Keystone and checks the record counts against source totals.
2. **Reconcile to the ledger.** Finance and the analyst agree that the balance sheet in Keystone equals the ledger by line, within the reconciliation tolerance. Unexplained differences are cleared before calculation.
3. **Map products.** Map each product to stable funding or required funding categories using *Net Stable Funding Ratio Calculation*. New products are agreed with the reviewer and recorded.
4. **Calculate NSFR.** Run the ratio for the group and for significant currencies, and compare with the prior month and with the quarterly filed value.
5. **Calculate NCCF.** Run the cumulative cash flow by bucket and currency with the behavioural assumptions, identifying the survival horizon by comparison with the survival horizon in *Net Cumulative Cash Flow and Survival Horizon: Parameter Schedule*.
6. **Review.** The reviewer checks mappings and explains movements of both measures; the Oversight analyst challenges assumptions that have changed.
7. **Sign off and submit.** The Head of Liquidity Management signs the results and submits the NCCF return, and for quarter-end months the NSFR return, through the regulatory reporting channel in Ledgerline by the deadline.
8. **Report.** Results go to ALCO and to the Group Treasurer, with limit status as set in the policy schedules. Any trigger for the contingency funding plan is escalated at once.

## Controls

Reconciliation to the ledger every month; four-eyes review and sign-off; separate approval of any change to behavioural assumptions by ALCO; independent challenge by Liquidity and IRRBB Oversight each quarter.

## Exceptions and escalation

A reconciliation that cannot be closed, a result outside limits, or a filing that may miss its deadline goes to the Head of Liquidity Management and, if needed, the Group Treasurer. A resubmission to the regulator is approved by the Group Treasurer.

## Records

Data loads, reconciliations, mappings, results and filings are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Returns filed on or before the deadline, reconciliation differences, resubmissions, challenge findings closed on time.

## Related documents

*Daily LCR Production and Sign-Off*, *Liquidity and Funding Risk Policy*, *Asset-Liability Committee (ALCO): Terms of Reference*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.7 | 2025-09-08 | Added significant currencies | Head of Liquidity Management |
| 1.8 | 2026-03-16 | NCCF return steps revised | Head of Liquidity Management |
