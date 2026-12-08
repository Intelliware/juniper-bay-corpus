---
title: "Foreign Currency Translation and Revaluation: Parameter Schedule"
id: fx-translation-and-revaluation-parameters
division: finance
classification: confidential:finance
doc_type: parameter-schedule
owner: "Head of Financial Reporting"
version: "3.2"
effective: 2026-01-15
review: 2027-01-15
summary: "Current closing-rate snapshot time, rate source tolerances, revaluation tolerances and the hedge effectiveness review band used in the month-end FX process."
systems: [anchor, market-data-hub]
policies: [accounting-policy-manual]
refers_to: [fx-translation-and-revaluation, sop-fx-revaluation]
related: [fx-translation-and-revaluation, sop-fx-revaluation, finance-quarterly-review-fy2026-q4, faster-close-status-report]
supersedes: [fx-translation-and-revaluation-parameters-v1]
---

# Foreign Currency Translation and Revaluation: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values named in *Foreign Currency Translation and Revaluation*. It is confidential to Finance. The Head of Financial Reporting approves the values, with the Group Treasurer consulted on the hedge band, and Financial Reporting loads them into the revaluation and translation jobs in Anchor. The step-by-step month-end procedure, which uses these values, is *Month-End FX Revaluation*.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Closing-rate snapshot time | 16:05 ET on the last business day of the month | 2026-01-15 | 16:30 ET | Head of Financial Reporting | Earlier snapshot supports the faster close |
| Independent check rate | Bank of Canada daily rate for the same business day | 2026-01-15 | Same | Head of Financial Reporting | Unchanged |
| Rate source tolerance | Ticker snapshot within 0.15% of the independent rate | 2026-01-15 | 0.10% | Head of Financial Reporting | Widened because the snapshot is taken earlier than the independent rate |
| Switch to daily average rates | When a currency moves more than 2.75% from its opening rate within the month | 2026-01-15 | 3.50% | Head of Financial Reporting | Protects income translation in volatile months |
| Revaluation tolerance, per ledger account | CAD 6,750 unexplained difference per month | 2026-01-15 | CAD 8,500 | Head of Financial Reporting | Reduces the manual review queue |
| Revaluation tolerance, total | CAD 285,000 unexplained difference per month | 2026-01-15 | CAD 340,000 | Head of Financial Reporting | A larger total stops the close until it is explained |
| Hedge effectiveness review band | Dollar-offset ratio outside 82% to 122% for a month | 2026-01-15 | 80% to 125% | Head of Financial Reporting, with the Group Treasurer | Triggers a review of the net investment hedge |
| Monthly hedge assessment | Day 3 of the close | 2026-01-15 | Day 5 | Head of Financial Reporting | Brought forward with the close calendar |

## Review triggers

Financial Reporting reviews the schedule every year and sooner when:

- The month-end close calendar changes the day on which revaluation runs.
- The independent rate differs from the Ticker snapshot by more than the tolerance in two months in any quarter.
- The group designates a new net investment or changes the functional currency of an entity.
- Unexplained revaluation differences exceed the total tolerance in any month.

## Worked example with current values

At the month end, Ticker's snapshot at 16:05 ET gives USD/CAD 1.3900, and the Bank of Canada rate for the day is 1.3894.

1. Difference = (1.3900 - 1.3894) / 1.3894 = 0.0432%, which is inside the 0.15% tolerance, so 1.3900 is the closing rate.
2. The currency moved 2.2% from its opening rate in the month, below the 2.75% trigger, so average rates stay monthly.
3. A USD 2,400,000 receivable booked at 1.3550 produces a revaluation gain of 2,400,000 x 0.0350 = CAD 84,000. After posting, the ledger account shows an unexplained difference of CAD 4,300 against the sub-ledger, inside the CAD 6,750 account tolerance, so the close continues.
4. The net investment hedge shows a dollar-offset ratio of 96%, inside the 82% to 122% band, so no review is needed.
