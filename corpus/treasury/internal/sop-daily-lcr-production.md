---
title: "Daily LCR Production and Sign-Off"
id: sop-daily-lcr-production
division: treasury
classification: internal
doc_type: sop
owner: "Head of Liquidity Management"
version: "3.0"
effective: 2026-05-04
review: 2027-05-04
summary: "How Liquidity Management loads data feeds, checks data quality, runs the daily liquidity coverage ratio, explains variances, tests limits and escalates."
systems: [treasury-ops, tributary, keystone-alm]
policies: [liquidity-risk-policy]
refers_to: [lcr-calculation, lcr-calculation-parameters, sop-contingency-funding-activation]
related: [treasury-liquidity-management-procedure, liquidity-risk-policy, osfi-lar-compliance-mapping, sop-monthly-nsfr-and-nccf, treasury-liquidity-management-overview]
---

# Daily LCR Production and Sign-Off

## Purpose

The liquidity coverage ratio (LCR) compares the bank's high-quality liquid assets with its expected net cash outflows over the next 30 days. OSFI sets a minimum, and the bank sets its own management limits above it. This procedure describes how Liquidity Management produces the ratio every business day, checks its inputs, explains movements and escalates when a limit is approached.

## Scope

The consolidated LCR and the LCR in significant currencies, produced in Keystone using balances from Tributary and positions from Sounding Line. Monthly regulatory filing is covered in the Capital and Liquidity reporting calendar; NSFR and NCCF are covered in *Monthly NSFR and NCCF Reporting*.

## Roles

| Role | Responsibility |
|---|---|
| Liquidity analyst | Runs the feeds checks and the calculation |
| Liquidity reviewer | Reviews data quality and variance explanations |
| Head of Liquidity Management | Signs the daily LCR and decides on action |
| Liquidity and IRRBB Oversight analyst | Independently recalculates and challenges |
| Group Treasurer | Receives escalations at limit levels |

## Trigger and frequency

Every business day. The report is published in the morning, using the prior day's close, and a flash view is taken during the day on stressed days.

## Before you start

Check that Tributary has loaded the prior-day balances for deposits, loans, derivatives and securities, and that Sounding Line has the collateral and the central bank balances. Open the run checklist in Keystone.

## Procedure

1. **Check the feeds.** The analyst confirms every feed has arrived by its cut-off and that record counts and totals agree with the source system. A missing feed is logged and chased with Technology.
2. **Run data quality checks.** Keystone applies completeness, validity and reasonableness checks. The analyst clears or explains every failure; unresolved failures stop the run unless the reviewer approves a documented proxy.
3. **Map to run-off categories.** New products and accounts are mapped to the run-off and inflow categories in *Liquidity Coverage Ratio Calculation*. The analyst checks any new mapping with the reviewer before it is used.
4. **Calculate.** Run the calculation for the group and for significant currencies. Keystone produces HQLA by level, outflows, inflows and the ratio.
5. **Explain variances.** Compare with the prior day and the 20-day average. Variances above the explanation threshold in *Liquidity Coverage Ratio Calculation: Parameter Schedule* need a written reason: a large deposit movement, a maturity, a collateral move or a data change.
6. **Check against limits.** Compare the ratio to the management minimum, the early-warning level and the stage triggers in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*. Record the result.
7. **Sign off.** The reviewer checks, and the Head of Liquidity Management signs the daily LCR in Keystone before the report is released.
8. **Publish and escalate.** Publish the report to the distribution list. If a limit or trigger has been reached, follow the escalation steps below on the same day.

## Controls

Four-eyes on each run; independent recalculation by Liquidity and IRRBB Oversight at least monthly; change control for any change to mappings or calculation logic; feeds reconciled to the ledger monthly.

## Exceptions and escalation

An early-warning level is reported to the Head of Liquidity Management at once. A management limit breach is reported the same day to the Group Treasurer, the Chief Financial Officer and the Chief Risk Officer. A trigger for the contingency funding plan is taken to the Group Treasurer immediately, who follows *Contingency Funding Plan Activation*.

## Records

Run logs, data quality results, variance explanations and sign-offs are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Report published by the morning deadline, runs completed without a proxy, variance explanations on time, independent recalculation differences.

## Related documents

*Liquidity Management: Operating Procedure*, *Liquidity and Funding Risk Policy*, *Meeting OSFI Liquidity Adequacy Requirements (LAR) Guideline: Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.9 | 2025-10-20 | Added significant currencies | Head of Liquidity Management |
| 3.0 | 2026-05-04 | Run-off mapping step added | Head of Liquidity Management |
