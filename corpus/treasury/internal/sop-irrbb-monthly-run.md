---
title: "Monthly IRRBB Measurement and Reporting"
id: sop-irrbb-monthly-run
division: treasury
classification: internal
doc_type: sop
owner: "Head of Asset-Liability Management"
version: "2.2"
effective: 2026-04-20
review: 2027-04-20
summary: "How Asset-Liability Management loads data, checks assumptions, runs EVE and NII measures, tests limits and reports to ALCO each month."
systems: [keystone-alm]
policies: [irrbb-policy]
refers_to: [irrbb-eve-and-nii, irrbb-eve-and-nii-parameters, mortgage-prepayment-model, mortgage-prepayment-model-parameters, non-maturity-deposit-model, non-maturity-deposit-model-parameters]
related: [irrbb-policy, osfi-b12-compliance-mapping, treasury-asset-liability-management-overview, alco-terms-of-reference, irrbb-model-replacement-charter]
---

# Monthly IRRBB Measurement and Reporting

## Purpose

Interest rate risk in the banking book (IRRBB) is the risk that changes in interest rates reduce the value of the bank's equity or its net interest income. This procedure sets out the monthly cycle in which Asset-Liability Management measures both, checks them against limits and reports to the Asset-Liability Committee (ALCO).

## Scope

The consolidated banking book in Canadian and US dollars and other currencies above the materiality set in the *Interest Rate Risk in the Banking Book Policy*, using Keystone. Trading book risk is out of scope.

## Roles

| Role | Responsibility |
|---|---|
| ALM analyst | Loads data, runs models, prepares the report |
| ALM modeller | Maintains assumption sets and the behavioural models |
| ALM reviewer | Reviews data, assumptions and results |
| Liquidity and IRRBB Oversight analyst | Independent challenge and limit monitoring |
| Head of Asset-Liability Management | Signs the report and presents to ALCO |

## Trigger and frequency

Monthly, after month-end balances are final in the ledger. A flash estimate is produced mid-month for large movements in rates.

## Before you start

Check that Tributary has delivered the month-end positions for loans, deposits, securities and derivatives, and that the interest rate scenarios and curves for the month are loaded in Keystone.

## Procedure

1. **Load and reconcile.** The analyst loads positions and reconciles the totals to the ledger. Differences above the reconciliation tolerance are explained before the run.
2. **Check the assumptions.** Confirm that behavioural assumptions are current: the mortgage prepayment model in *Mortgage Prepayment Behavioural Model*, and the non-maturity deposit replicating portfolio in *Non-Maturity Deposit Replicating Portfolio*. Any change since last month needs approval recorded in the model register.
3. **Run economic value of equity.** Run the six standard rate shocks and compute the change in economic value of equity (EVE), as defined in *Interest Rate Risk in the Banking Book: EVE and NII*.
4. **Run net interest income.** Run the NII simulation under the parallel up and down shocks and the base case over the 12-month horizon, with the balance sheet assumptions approved in the plan.
5. **Review.** The reviewer checks that results move in the expected direction against the prior month and the market moves, and signs the run checklist.
6. **Test limits.** Compare results with limits and early-warning levels in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*. Record the status and any headroom.
7. **Challenge.** The Oversight analyst recalculates a sample, reviews limit status and raises challenges before the report goes out.
8. **Report.** The Head of Asset-Liability Management signs the report. It goes to ALCO with explanations, the hedging position and recommended actions.

## Controls

Reconciliation to the ledger; model changes only through the model register and Model Risk Management; four-eyes on every run; quarterly backtest of behavioural assumptions; annual review of scenarios.

## Exceptions and escalation

A limit breach is reported the same day to the Group Treasurer, the Chief Financial Officer and the Chief Risk Officer, with proposed action, and is on ALCO's next agenda. An early-warning level is reported to the Head of Asset-Liability Management at once. A failed run that will miss the reporting date is raised with the Group Treasurer.

## Records

Runs, assumptions, reviews, limit tests and ALCO reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Report issued by the ALCO pack date, runs completed first time, assumptions updated on schedule, challenge findings closed.

## Related documents

*Interest Rate Risk in the Banking Book Policy*, *Meeting OSFI Guideline B-12 Interest Rate Risk Management: Compliance Mapping*, *IRRBB Model Replacement: Programme Charter*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-10-13 | Challenge step added | Head of Asset-Liability Management |
| 2.2 | 2026-04-20 | Assumption checks clarified | Head of Asset-Liability Management |
