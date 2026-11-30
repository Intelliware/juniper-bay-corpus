---
title: "Trade Capture, Confirmation and T+1 Affirmation"
id: sop-trade-capture-and-confirmation
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Capital Markets Middle Office"
version: "2.3"
effective: 2026-03-30
review: 2027-03-30
summary: "How trades are booked on time, validated, confirmed with counterparties and affirmed on the trade date to meet next-day settlement, with escalation of unconfirmed trades."
systems: [crestline, clearpoint, equities-oms]
policies: [trading-limits-policy]
related: [capital-markets-capital-markets-middle-office-procedure, trade-lifecycle-automation-charter, capital-markets-capital-markets-middle-office-overview, sop-daily-pnl-signoff, equity-trading-operating-guide]
---

# Trade Capture, Confirmation and T+1 Affirmation

## Purpose

Canadian and US securities now settle on the next business day after the trade (T+1). That leaves one evening to book, match and affirm each trade, so a late or wrong booking quickly becomes a settlement fail. This procedure sets the booking deadlines and the checks the Middle Office applies so that every trade is booked correctly, confirmed with the counterparty and affirmed on the trade date.

## Scope

Trades in equities, fixed income, foreign exchange and listed and over-the-counter derivatives booked in Crestline or Spinnaker and settled through Clearpoint. Block allocation to client accounts is covered in *Block Order Allocation and Average Pricing*.

## Roles

| Role | Responsibility |
|---|---|
| Trader or sales trader | Books or approves the trade in the front-office system by the deadline |
| Trade capture analyst | Validates booked trades and corrects errors with the trader's agreement |
| Confirmation analyst | Sends and matches confirmations, affirms in Clearpoint |
| Break team lead | Owns unmatched and unconfirmed trades |
| Head of Capital Markets Middle Office | Owns the procedure |

## Trigger and frequency

Every trading day. Trades are validated continuously from execution; affirmation runs in the evening of the trade date.

## Before you start

You need Crestline and Spinnaker blotter views, the Clearpoint match queue and the standing settlement instruction tables. Check that reference data for new counterparties and securities is loaded.

## Procedure

1. **Book at execution.** The trader books each trade in Crestline or Spinnaker at the time of execution, and no later than the booking deadline for the desk. Late bookings are recorded as exceptions.
2. **Validate.** The capture analyst checks every trade against its ticket or order: security, quantity, price, side, counterparty, trade and settlement date, currency and account. Breaks are fixed with the trader's confirmation in the system, never by changing a field silently.
3. **Release to Clearpoint.** Validated trades flow to Clearpoint, which generates the confirmation and standing settlement instruction request.
4. **Match.** For electronic confirmation, Clearpoint matches our record with the counterparty's. For voice or non-electronic counterparties, the confirmation analyst sends the confirmation and records the response.
5. **Affirm on trade date.** The confirmation analyst affirms all matched trades in Clearpoint on the trade date, before the market's affirmation deadline. Trades not matched at the deadline are listed for the break team lead.
6. **Resolve breaks.** The break team lead assigns each unmatched trade to an analyst, who contacts the counterparty. Corrections are made in the booking system by the trade capture analyst, with the trader's approval.
7. **Escalate.** A trade still unconfirmed at the end of the trade date goes to the desk head. A trade not confirmed by the next morning goes to the Head of Capital Markets Middle Office and is reported to Market Risk if it affects risk.
8. **Report.** The break team lead publishes the daily break and ageing report before the market opens.

## Controls

Four-eyes on corrections to economic terms; no amendment to a booked trade without a reason code; daily reconciliation of booked trades to Clearpoint; weekly review of late bookings by desk.

## Exceptions and escalation

An exception is a booking after the deadline, an unmatched trade at the affirmation deadline, or a settlement instruction missing for a counterparty. The desk head decides whether to cancel and rebook, accept the exposure or call the counterparty. Any fail with financial impact is reported to the Head of Capital Markets Middle Office the same day.

## Records

Trade tickets, confirmations, break logs and approvals are retained under the *Records Management and Retention Policy* and the trade record-keeping rules.

## Service levels and measures

Trades booked by the deadline, trades affirmed on trade date, unconfirmed trades by age, settlement fails attributable to the bank. The Middle Office scorecard goes to the Capital Markets Risk Committee quarterly.

## Related documents

*Daily Trade Break and Unconfirmed Trade Escalation Procedure*, *Trade Lifecycle Automation: Programme Charter*, *Daily P&L Attribution and Sign-Off*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-06-02 | Rewritten for T+1 | Head of Capital Markets Middle Office |
| 2.3 | 2026-03-30 | Added break ageing report | Head of Capital Markets Middle Office |
