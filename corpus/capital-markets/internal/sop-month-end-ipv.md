---
title: "Month-End Independent Price Verification"
id: sop-month-end-ipv
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Capital Markets Middle Office"
version: "2.4"
effective: 2026-02-09
review: 2027-02-09
summary: "How independent prices are sourced, compared with desk marks, adjusted and taken to the valuation committee at each month end."
systems: [crestline, market-data-hub]
policies: [market-risk-policy, accounting-policy-manual]
refers_to: [derivative-valuation-and-ipv, derivative-valuation-and-ipv-parameters]
related: [sop-daily-pnl-signoff, capital-markets-capital-markets-middle-office-overview, rates-derivatives-operating-guide, market-risk-policy, sop-new-trading-product-approval]
---

# Month-End Independent Price Verification

## Purpose

A trading desk marks its own positions every day, and those marks drive profit and loss and the financial statements. Independent price verification (IPV) is the check by a team that does not trade: it compares each desk mark with an independent price, and corrects marks that are too far away. This procedure describes the monthly run and the valuation reserves that follow it.

## Scope

All positions measured at fair value in Crestline, grouped by the fair value hierarchy levels used for financial reporting. Daily checks on liquid books follow a shorter variant, described in the same steps without the committee pack.

## Roles

| Role | Responsibility |
|---|---|
| IPV analyst | Sources prices, runs comparisons, drafts adjustments |
| Valuation specialist | Reviews model-priced and illiquid positions |
| Desk head | Explains variances and agrees or contests adjustments |
| Product Control reviewer in Finance | Reviews adjustments for accounting treatment |
| Valuation Committee | Approves adjustments and reserves |

## Trigger and frequency

Each month end, starting on the last business day, with the committee meeting in the first week of the next month. Liquid books are verified daily.

## Before you start

You need Ticker feeds, dealer quote and consensus service data, Crestline mark reports and the current tolerance and reserve tables listed in *Derivative Valuation and Independent Price Verification: Parameter Schedule*.

## Procedure

1. **Freeze the marks.** At month end the analyst takes a copy of desk marks, positions and sensitivities from Crestline and stores it with a time stamp.
2. **Source independent prices.** Collect prices from Ticker, exchange settlements, dealer quotes and consensus data. Record the source, the time and the observability of each price.
3. **Compare.** For each position, compute the difference between the desk mark and the independent price, and multiply by the position's sensitivity to give a value variance.
4. **Test tolerance.** Compare each variance with the tolerance for its instrument group in the schedule. Items inside tolerance are passed.
5. **Investigate breaches.** For each breach the analyst asks the desk for evidence, reviews trades or quotes near the mark and decides whether the desk mark is supported.
6. **Calculate adjustments.** For unsupported marks, calculate the adjustment to the independent value. Add reserves for bid-offer, model uncertainty, concentration and illiquidity under the rules in the schedule.
7. **Review.** The Finance Product Control reviewer checks the accounting treatment and the valuation specialist checks the model-based items.
8. **Committee.** The IPV analyst prepares the pack: summary by desk and level, breaches, adjustments, reserves and open points. The Valuation Committee approves, amends or rejects each adjustment.
9. **Book.** After approval, Finance books the adjustments and the IPV team confirms the entries in Crestline.

## Controls

Independent sources only; no trader may supply or change a price; adjustments over the committee's delegated amount require the full committee; a quarterly review of source quality and an annual review of tolerance levels.

## Exceptions and escalation

Positions with no observable price, desks that do not respond within the working-day limit, and aggregate variances above the committee threshold are escalated to the Head of Capital Markets Middle Office and the Chief Financial Officer's delegate. Large Level 3 changes are also reported to the Capital Markets Risk Committee.

## Records

Price evidence, variance reports, committee packs and minutes are retained under the *Records Management and Retention Policy*.

## Service levels and measures

IPV completed before the committee date, share of positions with independent evidence, breaches cleared, adjustments approved and booked on time.

## Related documents

*Derivative Valuation and Independent Price Verification*, *Daily P&L Attribution and Sign-Off*, *Accounting Policy Manual*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.3 | 2025-08-04 | Added source quality review | Head of Capital Markets Middle Office |
| 2.4 | 2026-02-09 | Committee pack contents revised | Head of Capital Markets Middle Office |
