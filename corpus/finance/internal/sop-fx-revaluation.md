---
title: "Month-End FX Revaluation"
id: sop-fx-revaluation
division: finance
classification: internal
doc_type: sop
owner: "Head of Financial Reporting"
version: "2.5"
effective: 2026-02-02
review: 2027-02-02
summary: "How closing rates are captured, foreign currency balances are revalued, the US subsidiary is translated and the results are reviewed at month end."
systems: [anchor, market-data-hub]
policies: [accounting-policy-manual]
refers_to: [fx-translation-and-revaluation, fx-translation-and-revaluation-parameters]
related: [sop-month-end-close, accounting-policy-manual, ifrs-compliance-mapping, finance-financial-reporting-procedure]
---

# Month-End FX Revaluation

## Purpose

The bank holds assets and liabilities in several currencies, and Juniper Bay Securities USA LLC reports in US dollars. At each month end, the balances in foreign currencies must be restated at current exchange rates so that the ledger shows their Canadian dollar value correctly. This procedure sets out the steps.

## Scope

Monetary assets and liabilities denominated in currencies other than the functional currency of each entity, in Anchor; the translation of the US subsidiary's results into Canadian dollars in Ledgerline; and the associated hedge entries. Trading book positions are revalued daily by Capital Markets and are not in scope.

## Roles

| Role | Responsibility |
|---|---|
| Market data analyst (Capital Markets) | Provides the approved month-end rate file from Ticker |
| Financial accountant (FX) | Runs the revaluation and the translation |
| Reviewer | Reviews rates and results |
| Treasury accountant | Confirms hedge designations and the net investment hedge balance |
| Head of Financial Reporting | Approves the results |

## Trigger and frequency

Monthly, at WD +2 of the close. The translation of the US subsidiary happens in the consolidation at WD +4.

## Procedure

1. On the last business day, the market data analyst publishes the closing and average rate files in Ticker, using the rate source set in the *Accounting Policy Manual* and the cut-off time stated in the methodology.
2. The financial accountant downloads the files, checks that every currency with a balance has a rate, and compares each rate with the prior month for unusual moves.
3. If a rate is missing, the accountant requests it from the market data analyst the same day. A rate is not estimated or copied without approval from the reviewer.
4. The accountant loads the rates into Anchor and locks the rate table for the period.
5. The accountant runs the revaluation of monetary items in each entity. Anchor restates the balance at the closing rate and posts the difference to foreign exchange gains and losses.
6. Non-monetary items carried at historical cost are not revalued; the accountant checks that none were included in error.
7. The accountant reconciles revaluation results to the trial balance and, for the largest currencies, calculates an independent expectation from average positions and rate movement.
8. The Treasury accountant confirms the net investment hedge of the US subsidiary and the balance of the hedging instruments, and posts hedge entries through other comprehensive income as the accounting policy requires.
9. In the Ledgerline consolidation, the accountant translates the US subsidiary's assets and liabilities at the closing rate, and income and expenses at the monthly average rate. Equity is carried at historical rates.
10. The translation difference is recorded in other comprehensive income as the cumulative translation adjustment, and the accountant reconciles its movement for the month.
11. The reviewer examines the rates, the revaluation results, the translation and the reconciliation, and signs.
12. The Head of Financial Reporting reviews the effect on the result and the explanation for large movements before the close is signed.

## Controls

- Rate source and timing documented and approved; rate tables locked after load.
- Independent review by someone not involved in the run.
- Reconciliation of revaluation to ledger balances.
- Analytical review of foreign exchange results against rate moves.

## Exceptions and escalation

If the rate file is late, the accountant uses the previous day's published rate only with the Head of Financial Reporting's approval and re-runs the revaluation when the final file arrives. Rate differences found after the lock are corrected in the next period unless they are above the review level in the parameter schedule.

## Records

Rate files, runs, reconciliations and review sign-offs are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Rate file delivered by the calendar time; revaluation complete at WD +2; unexplained differences; late rate corrections.

## Related documents

*Foreign Currency Translation and Revaluation*; its parameter schedule; *Month-End and Quarter-End Close*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-08-25 | Rate lock added | Head of Financial Reporting |
| 2.5 | 2026-02-02 | Net investment hedge confirmation step | Chief Financial Officer |
