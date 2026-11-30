---
title: "Foreign Exchange Services: Pricing and Risk Parameters"
id: fx-services-pricing-and-parameters
division: capital-markets
classification: confidential:capital-markets
doc_type: pricing-parameters
owner: "Head of Global Markets Products, Capital Markets"
version: "1.0"
effective: 2026-04-06
review: 2027-04-06
summary: "Mark-up bands, sales discretion, credit and quote controls for Foreign Exchange Services."
systems: [flux-fx, crestline, market-data-hub, collateral-mgmt]
products: [fx-services]
policies: [trading-limits-policy, wholesale-credit-policy]
related: [fx-services-operating-guide, fx-services-product-sheet, electronic-fx-expansion-charter, trading-limits-policy-limits-schedule]
---

# Foreign Exchange Services: Pricing and Risk Parameters

## Purpose and scope

This document sets the pricing and risk parameters for Foreign Exchange Services: spot, forward and swap FX for corporate and institutional clients, including electronic execution through Flux. It is used by FX sales, the FX trading desk and the Capital Markets Middle Office. The *Foreign Exchange Services: Staff Operating Guide* describes the process; this document holds the numbers. Overnight and intraday position limits for the desk are in the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Mark-up bands

| Client segment and ticket | Standard mark-up over the mid rate |
|---|---|
| Corporate, spot, USD/CAD, ticket below USD 150,000 | 13.5 basis points |
| Corporate, spot, other G10 pairs | 17.5 basis points |
| Institutional, spot, G10 majors | Floor of 0.6 pips |
| Forwards and swaps | Spot mark-up plus the forward-point charge in Crestline |

Mark-ups are configured by tier in Flux and Crestline. The electronic client stream applies the same bands; a client segment that trades electronically only may be offered a lower band by Global Markets Products.

## Sales discretion

Sales traders may reduce a standard mark-up by up to 4 basis points without approval. The Head of FX Sales may reduce it by up to 9 basis points. Anything beyond 9 basis points requires the Head of Global Markets – Foreign Exchange and is recorded as an exception.

## Credit parameters for forwards

Pre-settlement exposure is charged at 6.4 percent of notional for forwards up to 12 months, scaled by tenor above that. Unsecured forwards may not exceed a tenor of 21 months; longer tenors need a credit support annex or a collateral arrangement through Margin Call. Credit approval for the counterparty follows the *Wholesale Credit Policy*.

## Electronic quote controls

- Flux rejects any client quote older than 340 milliseconds.
- The last-look window, where used for a client, is 55 milliseconds.
- A price-stream halt is triggered when the feed from Ticker is stale for more than 2.5 seconds.

## Who may change these parameters

Mark-up bands and discretion levels are changed by the Head of Global Markets Products, Capital Markets, with approval of the Head of Global Markets – Foreign Exchange. Credit parameters are changed only with Wholesale Credit Risk concurrence. Quote controls are changed through the Change Advisory Board.
