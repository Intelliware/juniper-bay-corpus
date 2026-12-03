---
title: "Foreign Currency Translation and Revaluation: Parameter Schedule (superseded)"
id: fx-translation-and-revaluation-parameters-v1
division: finance
classification: confidential:finance
doc_type: parameter-schedule
owner: "Head of Financial Reporting"
version: "3.1"
effective: 2025-07-17
review: 2026-01-15
summary: "Superseded version of the Foreign Currency Translation and Revaluation: Parameter Schedule, in force from 2025-07-17 until 2026-01-15."
systems: [anchor, market-data-hub]
policies: [accounting-policy-manual]
refers_to: [fx-translation-and-revaluation-parameters, fx-translation-and-revaluation, sop-fx-revaluation]
related: [fx-translation-and-revaluation-parameters]
superseded_by: fx-translation-and-revaluation-parameters
---

# Foreign Currency Translation and Revaluation: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-07-17 until 2026-01-15. It was replaced by the *Foreign Currency Translation and Revaluation: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-01-15. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose and status

This schedule held the calibrated values named in *Foreign Currency Translation and Revaluation*. It is confidential to Finance. The Head of Financial Reporting approves the values, with the Group Treasurer consulted on the hedge band, and Financial Reporting loads them into the revaluation and translation jobs in Anchor. The step-by-step month-end procedure, which uses these values, is *Month-End FX Revaluation*.

## Parameter values

| Parameter | Value | Effective | Approving body |
|---|---|---|---|
| Closing-rate snapshot time | 16:30 ET on the last business day of the month | 2025-07-17 | Head of Financial Reporting |
| Independent check rate | Bank of Canada daily rate for the same business day | 2025-07-17 | Head of Financial Reporting |
| Rate source tolerance | Ticker snapshot within 0.10% of the independent rate | 2025-07-17 | Head of Financial Reporting |
| Switch to daily average rates | When a currency moves more than 3.50% from its opening rate within the month | 2025-07-17 | Head of Financial Reporting |
| Revaluation tolerance, per ledger account | CAD 8,500 unexplained difference per month | 2025-07-17 | Head of Financial Reporting |
| Revaluation tolerance, total | CAD 340,000 unexplained difference per month | 2025-07-17 | Head of Financial Reporting |
| Hedge effectiveness review band | Dollar-offset ratio outside 80% to 125% for a month | 2025-07-17 | Head of Financial Reporting, with the Group Treasurer |
| Monthly hedge assessment | Day 5 of the close | 2025-07-17 | Head of Financial Reporting |

## Review triggers

Financial Reporting reviews the schedule every year and sooner when:

- The month-end close calendar changes the day on which revaluation runs.
- The independent rate differs from the Ticker snapshot by more than the tolerance in two months in any quarter.
- The group designates a new net investment or changes the functional currency of an entity.
- Unexplained revaluation differences exceed the total tolerance in any month.
