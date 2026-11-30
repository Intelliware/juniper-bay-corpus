---
title: "FX Forward and Swap Pricing"
id: fx-forward-pricing
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Global Markets – Foreign Exchange"
version: "1.4"
effective: 2026-04-06
review: 2027-04-06
summary: "How Juniper Bay builds a client FX forward or swap rate from spot, interest rate differentials, forward points, spread and credit charge."
systems: [flux-fx, crestline]
policies: [trading-limits-policy]
refers_to: [fx-forward-pricing-parameters, fx-services-pricing-and-parameters]
related: [fx-services-operating-guide, fx-services-product-sheet, trading-limits-policy, capital-markets-global-markets-foreign-exchange-overview, electronic-fx-expansion-charter]
---

# FX Forward and Swap Pricing

## Purpose and scope

This methodology describes how Flux and Crestline price outright forwards and FX swaps for corporate and institutional clients, from the theoretical forward rate to the all-in rate a client sees. It is used by FX sales, the FX trading desk and the Capital Markets Middle Office. Spot mark-ups and the credit exposure charge sit in the *Foreign Exchange Services: Pricing and Risk Parameters*; the forward-specific parameters are in the *FX Forward and Swap Pricing: Parameter Schedule*. The desk's net open position limits are in the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Formula

Step 1. Theoretical (mid) forward rate by covered interest parity, for a pair quoted as quote currency per unit of base currency:

```text
F_mid = S x (1 + r_quote x d / B_quote) / (1 + r_base x d / B_base)
```

Step 2. Forward points, in pips (one pip is 0.0001 for most pairs):

```text
Points = (F_mid - S) x 10,000       positive = premium, negative = discount
```

Step 3. Client rate, where the bank sells the base currency forward (reverse the signs when it buys):

```text
Client rate = F_mid + Spot mark-up + Forward-point charge x Size factor + Credit add-on
Credit add-on (pips) = Rate per 30 days x d / 30        unsecured forwards only
```

Step 4. FX swap points are the difference between the far-leg and near-leg forward points, so a swap with a spot near leg has far-leg points as its swap points.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| S | Spot rate | quote per base | Flux, from the Ticker feed |
| r_quote, r_base | Money-market rates for the two currencies | decimal | Ticker, Crestline curves |
| d | Days from spot date to value date | days | Crestline |
| B | Day-count basis for each currency | 365 or 360 | Conventions below |
| Spot mark-up | Segment and ticket mark-up over mid, converted to pips | pips | Foreign Exchange Services parameters |
| Forward-point charge | Tenor-banded charge by segment | pips | Parameter schedule |
| Size factor | Multiplier by ticket size on the forward-point charge | decimal | Parameter schedule |
| Credit add-on rate | Pips per 30 days by borrower rating band | pips | Parameter schedule |

## Conventions

- Canadian-dollar rates accrue actual/365 and US-dollar rates actual/360. USD/CAD spot settles on T+1; most other pairs settle on T+2.
- The forward date is counted from the spot date, adjusted modified following with the end-of-month rule.
- In practice the desk prices off market FX swap points, which include the cross-currency basis. The formula above is the benchmark that Crestline compares every quote against, and the difference is monitored as basis.
- Rates are carried to six decimals internally and the client rate is quoted to four decimals; points are shown to one decimal.
- Collateralized forwards (with a credit support annex) carry no credit add-on.

## Worked example

Illustrative values, not current parameters. A client buys USD 2,000,000 against Canadian dollars for value 182 days after spot. Spot is 1.3745, the CAD rate is 2.25% and the USD rate is 3.60%.

- F_mid = 1.3745 × (1 + 0.0225 × 182 / 365) / (1 + 0.0360 × 182 / 360) = 1.36508. Points are −94.2, a discount, because Canadian rates are below US rates.
- Assume an illustrative spot mark-up of 15.0 basis points, which is 20.62 pips at this spot. Assume an illustrative forward-point charge of 2.0 pips with a size factor of 1.00, and a credit add-on rate of 0.20 pips per 30 days. The credit add-on is 0.20 × 182 / 30 = 1.21 pips.
- Total spread = 20.62 + 2.00 + 1.21 = 23.83 pips.
- Client rate = 1.36508 + 0.002383 = 1.36746, quoted as 1.3675. The client pays CAD 2,735,000 for USD 2,000,000.

## Parameters

The calibrated parameters are the forward-point charge grid by segment and tenor, the size factors, and the credit add-on rate by rating band. Current values are in the *FX Forward and Swap Pricing: Parameter Schedule*. The spot mark-up and the pre-settlement credit exposure charge for forwards are in the *Foreign Exchange Services: Pricing and Risk Parameters*.

## Controls and governance

The Head of Global Markets – Foreign Exchange owns the method. Flux quote engines and Crestline forward pricing are changed only through the Change Advisory Board, and any change must reproduce the worked example above. Capital Markets Middle Office compares every booked forward with a reference rate each day and reports differences above the tolerance in *Derivative Valuation and Independent Price Verification*. Sales discretion over the mark-up, and its approval levels, follow the Foreign Exchange Services parameters.

## Regulatory basis

Forward pricing is a market convention. Client disclosure and fair dealing obligations are set by CIRO rules and Juniper Bay's *Fair Treatment* standards; they are not restated here. Credit exposure for forwards is capitalized under OSFI's Capital Adequacy Requirements for counterparty credit risk.

## Related documents

*Foreign Exchange Services: Staff Operating Guide*, *Trading Book Limits and Delegation Policy*, *Derivative Valuation and Independent Price Verification*.
