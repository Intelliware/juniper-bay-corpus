---
title: "Credit card (all personal cards): Pricing and Risk Parameters"
id: credit-card-pricing-and-parameters
division: retail
classification: confidential:retail
doc_type: pricing-parameters
owner: "Head of Cards Products, Personal Banking"
version: "4.1"
effective: 2026-02-01
review: 2027-02-01
summary: "Confidential decision cut-offs, exposure limits, limit-increase and minimum payment rules common to all personal credit cards."
systems: [pilot, cardinal, bureau-gateway, rewards-ledger, keelson]
products: [credit-card]
policies: [retail-credit-policy, model-risk-policy, pci-standard, fraud-mgmt-policy]
related: [credit-card-operating-guide, retail-credit-policy-limits-schedule, cash-back-card-pricing-and-parameters, travel-rewards-card-pricing-and-parameters, low-rate-card-pricing-and-parameters]
---

# Credit card (all personal cards): Pricing and Risk Parameters

Personal credit cards are decided by Pilot, the retail credit decision engine, and issued and managed on Cardinal. This document restates the card decision cut-offs from the *Retail Credit Decisioning Policy* and sets the parameters common to all personal cards: limit increases and the minimum payment. The product-specific parameters are in the pricing documents for each card. Where this document and the *Retail Credit Decisioning Policy* differ, that policy governs. All figures are fictional and illustrative. Staff guidance is in the *Credit card (all personal cards): Staff Operating Guide*.

## Decision cut-offs

Credit cards use an auto-decline cut-off of 580 on the bureau score. Branch and contact-centre staff cannot override a decline. A file with no bureau score (thin file) is always referred and never auto-declined. The score bands for referral follow the *Retail Credit Decisioning Policy*; the engine applies the card bands, not the personal loan bands.

## Debt service and exposure

The maximum TDS ratio for approval is 42 percent. Files between 42 and 46 percent are referred, and above 46 percent are declined. For credit cards the proposed payment is assumed at 3 percent of the limit when the TDS ratio is calculated. Maximum unsecured exposure for all cards combined is 20,000 Canadian dollars per client. The total unsecured exposure with the bank, across loans, lines and cards, may not exceed CAD 75,000 without approval from the Chief Retail Credit Officer. Underwriting managers may override the score by one band, up to 20 points, where the client has a 3-year deposit relationship and no overdraft events in 12 months. If the override rate exceeds 5 percent of decisions in a month, the Credit Risk Committee reviews the cut-offs.

## Cards that fall below the cut-off

A client who falls below the cut-off for an unsecured card may be offered the Secured Card, which is covered by a deposit. The offer must be made in the decline conversation and must not suggest that the client has been approved. See *Secured Card: Pricing and Risk Parameters*.

## Limit increases

Pilot reviews each card for a limit increase every six months. An automatic increase may be up to 18 percent of the current limit, subject to a clean payment record, the behaviour score and the exposure cap. A client may also ask for an increase, which is decided as a new application. Increases are never offered to a client who is in a hardship arrangement or has had a payment more than 30 days past due in the last 12 months.

## Minimum payment

The minimum payment is the interest and fees for the cycle plus 1.25 percent of the balance, or the full balance if it is small. The formula is configured on Cardinal. Payments are applied first to interest and fees, then to balances in an order set out in the cardholder agreement.

## Pricing

The purchase rate for each card is set by the Retail Pricing Committee. Discounts to card rates are not available at branch level. Goodwill refunds and fee reversals follow the *Retail Pricing Exception Authorities*.

## Model governance

Pilot scorecards are validated under the *Model Risk Management Policy*. Cut-off changes require Credit Risk Committee approval and testing before release.

## Who may change what

| Parameter | Decision owner |
|---|---|
| Cut-offs, TDS and exposure limits | Chief Retail Credit Officer through the Credit Risk Committee |
| Limit-increase rules | Head of Cards Products with Retail Credit Risk |
| Minimum payment formula | Head of Cards Products |
