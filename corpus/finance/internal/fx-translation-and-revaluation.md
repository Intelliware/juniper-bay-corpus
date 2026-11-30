---
title: "Foreign Currency Translation and Revaluation"
id: fx-translation-and-revaluation
division: finance
classification: internal
doc_type: calculation-methodology
owner: "Head of Financial Reporting"
version: "3.2"
effective: 2026-01-15
review: 2027-01-15
summary: "How Juniper Bay revalues foreign-currency monetary items at month end, translates its US subsidiary into Canadian dollars, and records translation differences and net investment hedges in other comprehensive income."
systems: [anchor, market-data-hub]
policies: [accounting-policy-manual]
refers_to: [fx-translation-and-revaluation-parameters, sop-fx-revaluation, accounting-policy-manual]
related: [fx-translation-and-revaluation-parameters, sop-fx-revaluation, accounting-policy-manual, finance-financial-reporting-overview, market-data-hub-system-overview]
---

# Foreign Currency Translation and Revaluation

## Purpose and scope

This methodology sets out the two ways foreign currency enters Juniper Bay's Canadian-dollar financial statements. The first is revaluation of monetary items (cash, loans, deposits, receivables and payables) that are denominated in a currency other than the functional currency of the entity that holds them. The second is translation of an entity whose functional currency is not the Canadian dollar, which for the group is chiefly Juniper Bay Securities USA LLC, into the group's presentation currency. It also covers hedges of the net investment in that entity. Financial Reporting runs the process in Anchor after each month end, using rates from Ticker, and the results appear in the consolidated statements, the segment reports and the regulatory returns. *Month-End FX Revaluation* gives the step-by-step procedure.

## Formula

```text
A. Revaluation of a monetary item (functional currency CAD)
   Revalued amount (CAD)   = Foreign amount x Closing rate
   Revaluation gain/(loss) = Foreign amount x (Closing rate - Carrying rate)
                             recognised in profit or loss
   Non-monetary items carried at historical cost are not revalued.

B. Translation of a foreign operation (functional currency not CAD)
   Assets and liabilities  = Foreign amount x Closing rate
   Income and expenses     = Foreign amount x Average rate for the period
   Equity (share capital, retained earnings brought forward) = historical rates
   Translation difference (CTA movement) =
       Closing net assets (CAD) - Opening net assets (CAD) - Net income (CAD, at average rate)
                                 +/- other equity movements at their rates
   The difference goes to other comprehensive income (OCI) in the CTA reserve.

C. Net investment hedge
   Hedge gain/(loss) on the effective portion = Hedged amount x (Closing rate - Opening rate)
                                                 (sign reversed for the hedging instrument)
   Net OCI = CTA movement + Hedge gain/(loss) on the effective portion
   The ineffective portion goes to profit or loss.

D. Recycling
   On disposal of the foreign operation, the accumulated CTA and hedge reserve for it
   are reclassified from OCI to profit or loss.
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Closing rate | Rate at the last business day of the month at the snapshot time | CAD per foreign unit | Ticker |
| Carrying rate | Rate at which the item was last booked or revalued | CAD per foreign unit | Anchor |
| Average rate | Average of the period's rates (monthly, or the average of monthly averages for a quarter) | CAD per foreign unit | Ticker |
| Opening rate | Closing rate of the prior period | CAD per foreign unit | Anchor |
| Hedged amount | Foreign net investment designated in the hedge | Foreign currency | Treasury hedge documentation |
| Net assets | Assets less liabilities of the foreign operation | Foreign currency | Anchor, sub-ledger of the subsidiary |

## Conventions

- **Functional currency** is decided per legal entity under IAS 21 and recorded in the *Accounting Policy Manual*. Juniper Bay Securities USA LLC uses the US dollar. All other group entities use the Canadian dollar unless the policy states otherwise.
- **Closing rate source:** the closing rate is the Ticker snapshot taken at the cut-off time on the last business day, with the Bank of Canada daily rate used as an independent check. Month-end falls on the last calendar day, and weekends and holidays use the last business day's rate.
- **Average rate:** an average of monthly rates is acceptable where rates did not move erratically. In a volatile month Financial Reporting uses daily rates.
- **Intragroup balances:** monetary intragroup balances are revalued in the entity that holds them, and the exchange difference does not eliminate on consolidation unless it forms part of the net investment.
- **Hedge accounting:** a net investment hedge is designated and documented at inception. Effectiveness is assessed monthly, and the effective portion goes to OCI.
- **Rounding:** rates are held to four decimals for the check and to six decimals for the booking. Amounts are rounded half up to the nearest cent in CAD and to the nearest thousand in presentation tables.
- **Timing:** revaluation and translation run on working day 2 of the close, and an out-of-tolerance difference stops the close until it is explained.

## Worked example

Illustrative values, not current parameters. Revaluation: a Canadian-dollar entity holds a USD 2,400,000 receivable booked at 1.3550. The closing rate is 1.3900, so the revaluation gain is 2,400,000 x (1.3900 - 1.3550) = CAD 84,000, recognised in profit or loss.

Translation of a US subsidiary for a quarter, in millions:

1. Opening net assets USD 3,000.0 at the opening rate of 1.3600 = CAD 4,080.0.
2. Net income USD 150.0 at the average rate of 1.3780 (the average of monthly rates 1.3720, 1.3790 and 1.3830) = CAD 206.7.
3. Closing net assets USD 3,150.0 at the closing rate of 1.3900 = CAD 4,378.5.
4. Translation difference = 4,378.5 - 4,080.0 - 206.7 = CAD 91.8, a gain in OCI.
5. A hedge of USD 1,500.0 of the net investment loses 1,500.0 x (1.3900 - 1.3600) = CAD 45.0 on the effective portion, recorded in OCI. Net OCI = 91.8 - 45.0 = CAD 46.8.

## Parameters

The calibrated parameters are the cut-off times for each rate source, the tolerance between the Ticker snapshot and the Bank of Canada rate, the tolerance for unexplained revaluation differences and the effectiveness test limit for net investment hedges. Current values are in the *Foreign Currency Translation and Revaluation: Parameter Schedule*.

## Controls and governance

The Head of Financial Reporting owns the method. Treasury and Financial Reporting agree the hedge designation, and the Audit Committee of the Board reviews hedge accounting each year. Financial Reporting reconciles revaluation postings to the sub-ledgers and to Ticker, and a second reviewer signs off the translation workbook before the close is released. The Ticker snapshot and its time stamp are retained as evidence, and Internal Audit tests the controls on rate sourcing every second year.

## Regulatory basis

IAS 21 The Effects of Changes in Foreign Exchange Rates governs the translation and the presentation of exchange differences, and IFRS 9 or IAS 39, according to the accounting policy election, governs hedge accounting. OSFI returns use the balances in Canadian dollars, and the Income Tax Act sets the tax treatment of foreign exchange gains and losses.

## Related documents

*Month-End FX Revaluation*, *Accounting Policy Manual*, *Financial Reporting: Unit Overview*, *Ticker System Overview*, *Anchor System Overview*.
