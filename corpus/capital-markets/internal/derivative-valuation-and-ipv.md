---
title: "Derivative Valuation and Independent Price Verification"
id: derivative-valuation-and-ipv
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Capital Markets Middle Office"
version: "3.0"
effective: 2026-05-04
review: 2027-05-04
summary: "How Juniper Bay values interest rate derivatives from CORRA and SOFR curves, applies valuation adjustments, and tests desk marks against independent prices."
systems: [crestline, market-data-hub]
policies: [market-risk-policy]
refers_to: [derivative-valuation-and-ipv-parameters]
related: [corra-compounding, bond-pricing-and-accrued-interest, rates-derivatives-operating-guide, market-risk-policy, capital-markets-capital-markets-middle-office-overview]
---

# Derivative Valuation and Independent Price Verification

## Purpose and scope

This methodology explains how Crestline values the trading book's interest rate swaps and similar derivatives, how valuation adjustments move a mid-market value to fair value, and how Capital Markets Middle Office independently verifies the desks' marks. It covers Canadian-dollar and US-dollar swaps, caps, floors and swaptions, and the independent price verification (IPV) of bonds, FX and swaptions. The results feed daily profit and loss, month-end financial reporting and market risk capital. Tolerances and escalation thresholds are calibrated values held in the *Derivative Valuation and Independent Price Verification: Parameter Schedule*.

## Formula

Step 1. Curve and discount factors. Zero rates are bootstrapped from OIS quotes: CORRA for Canadian dollars and SOFR for US dollars. Collateralized trades are discounted on the curve of the collateral currency.

```text
DF(t) = 1 / (1 + z(t))^t                         annual compounding
```

Step 2. Swap value for a fixed-rate receiver with notional N, fixed rate K and annual accrual factors a_k:

```text
PV_fixed = N x K x sum of a_k x DF(t_k)
PV_float = N x ( DF(t_0) - DF(t_n) )              single-curve OIS discounting
Value    = PV_fixed - PV_float
Par rate = ( DF(t_0) - DF(t_n) ) / sum of a_k x DF(t_k)
DV01     = N x sum of a_k x DF(t_k) x 0.0001
```

Step 3. Valuation adjustments, deducted from the mid value to reach fair value:

```text
Bid-offer reserve = DV01 x half of the bid-offer width in basis points
CVA = sum over periods of EE_t x PD(t-1,t) x LGD x DF_t
FVA = sum over periods of EE_t x funding spread x DF_t       (uncollateralized trades)
Fair value = Value - bid-offer reserve - CVA - FVA - model and concentration reserves
```

Step 4. IPV test. For each position, compare the desk mark with the independent price in the unit the market quotes (basis points of yield or par rate, pips or volatility points):

```text
Difference = desk mark - independent price
Variance   = Difference x position sensitivity (for example DV01)
Breach     = |Difference| > tolerance for the product
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| z(t) | Zero rate at maturity t | decimal | Crestline curve build from Ticker quotes |
| N, K | Notional and fixed rate | CAD, decimal | Crestline trade record |
| EE_t | Expected exposure in period t | CAD | Meridian |
| PD, LGD | Marginal probability of default and loss given default | decimal | Wholesale Credit Risk |
| Funding spread | Cost of funding uncollateralized exposure | decimal | Corporate Treasury |
| Independent price | Dealer quote, consensus, exchange settlement or observed trade | market unit | Ticker and third-party sources |

## Conventions

- The Valuation Committee approves adjustments and curve methodology monthly; Capital Markets Middle Office runs IPV monthly for most books and daily for liquid ones.
- Fair value follows the three-level hierarchy of IFRS 13: Level 1 for quoted prices, Level 2 where inputs are observable and Level 3 where significant inputs are not. Day-one profit on Level 3 positions is deferred.
- Valuations are as of the Toronto close; US-dollar curves use the New York close.
- Results are rounded to the cent only when posted to Anchor.
- A position with a stale or missing independent price is flagged for manual quote collection, never silently skipped.

## Worked example

Illustrative values, not current parameters. A CAD 100,000,000 five-year swap in which Juniper Bay receives a fixed 3.00% annually. The bootstrapped zero rates are 2.60%, 2.70%, 2.80%, 2.90% and 3.00% for one to five years, giving discount factors of 0.974659, 0.948111, 0.920493, 0.891946 and 0.862609.

- The annuity factor is 4.59782. PV_fixed = 100,000,000 × 0.03 × 4.59782 = CAD 13,793,453. PV_float = 100,000,000 × (1 − 0.862609) = CAD 13,739,122. Value = CAD 54,332.
- The par rate is (1 − 0.862609) / 4.59782 = 2.9882%. DV01 is CAD 45,978 per basis point.
- Bid-offer reserve, on an illustrative full width of 1.0 basis point, is 45,978 × 0.5 = CAD 22,989.
- CVA, from illustrative expected exposures of 1.1, 1.8, 2.2, 2.0 and 1.4 million, marginal default probabilities of 22, 24, 27, 29 and 31 basis points, and loss given default of 60%, is CAD 12,504.
- FVA, on an illustrative funding spread of 40 basis points over the same exposures, is CAD 31,181.
- Fair value = 54,332 − 22,989 − 12,504 − 31,181 = CAD -12,342. The adjustments total CAD 66,674.

IPV: the desk's marked par rate is 2.9882% and the consensus source shows 2.9757%. The difference is 1.25 basis points, and the variance is 1.25 × CAD 45,978 = CAD 57,473. The difference is compared with the par-rate tolerance for vanilla swaps, and the variance is added to the desk's aggregate for the escalation test. Both values are in the parameter schedule.

## Parameters

The calibrated parameters are the IPV tolerance for each product class, the escalation threshold for aggregate variance per desk, and the review frequency for each book. Current values are in the *Derivative Valuation and Independent Price Verification: Parameter Schedule*.

## Controls and governance

Capital Markets Middle Office owns this methodology and reports IPV results to the Valuation Committee. The valuation models are validated by Model Risk Management under the *Model Risk Management Policy*, and Market Risk reviews curve changes. Product Control reconciles Crestline fair values to Anchor at month end. An unresolved breach older than five business days is escalated to the Head of Capital Markets Middle Office and reported to the Capital Markets Risk Committee.

## Regulatory basis

Fair value follows IFRS 13 and IFRS 9. Prudent valuation for capital follows OSFI's Capital Adequacy Requirements and the market risk framework implemented through the FRTB programme. Counterparty credit exposure and the credit valuation adjustment capital charge are also set there; this document covers the accounting and risk valuation only.

## Related documents

*Market Risk Policy*, *CORRA Compounded in Arrears*, *Bond Pricing, Accrued Interest and Yield*, *Interest Rate Derivatives: Staff Operating Guide*.
