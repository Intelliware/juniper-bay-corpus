---
title: "Commodity Hedge Execution and Confirmation Procedure"
id: capital-markets-global-markets-commodities-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Global Markets – Commodities"
version: "1.0"
effective: 2026-05-18
review: 2027-05-18
summary: "Steps from client request to confirmed and collateralized commodity hedge."
systems: [crestline, clearpoint, collateral-mgmt, market-data-hub]
products: [commodities]
policies: [wholesale-credit-policy, kyc-standard]
related: [capital-markets-global-markets-commodities-overview, commodities-operating-guide, commodities-product-sheet, capital-markets-capital-markets-middle-office-overview]
---

# Commodity Hedge Execution and Confirmation Procedure

## Purpose and scope

This procedure covers executing, booking and confirming an over-the-counter commodity hedge for a corporate client of Global Markets – Commodities. It starts with an approved client and finishes with a confirmed, collateralized trade.

## Roles

Commodities sales, the commodities trader, the Middle Office confirmation team, Wholesale Credit Risk and Market Risk.

## Preconditions

The client has completed onboarding under the *Know Your Client Standard*, has an ISDA master agreement in place, an approved credit line and, where required, a credit support annex. Hedging purpose and underlying exposure are on file.

## Procedure

1. **Request.** The client requests a price by phone or chat. Sales confirms the exposure and tenor and records the request in Crestline.
2. **Check credit.** Sales checks the client's available line in Crestline; if it is insufficient the trade waits for credit approval. The desk has no authority to approve credit.
3. **Price.** The trader prices from curves in Ticker and the desk mark-up bands in the confidential pricing document. Any discount beyond sales discretion goes to the desk head.
4. **Execute.** The client accepts the price on a recorded line. Sales reads back the terms. Recording is retained for supervision.
5. **Book.** The trader books the trade in Crestline within 15 minutes, with the correct entity, reference price and settlement dates.
6. **Confirm.** Clearpoint generates the confirmation, and the Middle Office confirmation team sends it. The client has to return the signed confirmation; unconfirmed trades are tracked and escalated under the Middle Office break procedure.
7. **Collateralize.** If margin is required, Margin Call calculates the call; the Middle Office issues it and tracks receipt.
8. **Hedge.** The trader hedges the resulting position in the market within limits.
9. **Report.** Positions flow to Meridian overnight.

## Controls

Recorded lines, four-eyes review of booking terms, and daily review of unconfirmed trades. Breaches of the position limits are handled under the *Trading Book Limits and Delegation Policy*.
