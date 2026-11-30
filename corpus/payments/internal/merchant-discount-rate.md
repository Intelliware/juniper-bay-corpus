---
title: "Merchant Discount Rate and Pricing"
id: merchant-discount-rate
division: payments
classification: internal
doc_type: calculation-methodology
owner: "Head of Merchant Acquiring"
version: "1.8"
effective: 2026-05-01
review: 2027-05-01
summary: "How Juniper Bay builds a merchant's price from interchange, network assessments and acquirer margin, and how blended, interchange-plus and tiered pricing, uplifts, chargeback fees and reserves are calculated."
systems: [acquirer-host]
policies: [payments-risk-policy]
refers_to: [merchant-discount-rate-parameters, merchant-services-pricing-and-parameters]
related: [merchant-discount-rate-parameters, merchant-services-product-sheet, merchant-services-operating-guide, sop-merchant-onboarding, payments-merchant-acquiring-overview]
---

# Merchant Discount Rate and Pricing

## Purpose and scope

This methodology explains how Juniper Bay Payments prices card acceptance for merchants and how Wharf calculates what a merchant is charged each month. It covers the three pricing models offered (interchange-plus, blended and tiered), the extra charge for card-not-present sales, chargeback fees and the reserve that is held back from higher-risk merchants. Merchant Acquiring uses it to quote and to configure Wharf, Finance uses it to measure acquiring margin, and Business and Commercial Banking uses it when it sells Merchant Services. The blended-rate floor and the client-facing reserve rule for Merchant Services are set by Business and Commercial Banking in *Merchant Services: Pricing and Risk Parameters*; this method does not change them.

## Formula

The merchant discount is the sum of three costs, with the acquirer margin being the only part Juniper Bay keeps.

```text
Merchant discount = Interchange + Network assessments + Acquirer margin

Interchange-plus (per month, per merchant):
  Fees = SUM over card types of (Sales x interchange rate)
       + Sales x assessment rate
       + Sales x margin rate
       + Card-not-present sales x CNP uplift
       + Transactions x per-item fee
       + Debit transactions x (flat debit interchange + debit item fee)

Effective rate = Total fees / Total sales

Blended (one rate for all credit sales):
  Blended rate = ROUNDUP( (Expected interchange + assessments + margin
                 + expected per-item fees) / Expected credit sales , to 0.01% )

Tiered:
  Each transaction is placed in a qualified, mid-qualified or non-qualified
  tier, and the rate for that tier applies to its sales.

Chargeback fee = Number of chargebacks x chargeback fee
Reserve held   = Reserve rate x Monthly processed volume
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Interchange rate | Fee paid to the card issuer, set by the card networks for the card type and merchant category | % of sale; cents per debit transaction | Wharf, from the network fee schedule |
| Assessment rate | Network fee for using the card networks | % of sale | Wharf |
| Margin rate | Acquirer margin by merchant segment | % of sale | Parameter schedule |
| Per-item fee | Acquirer fee on each credit transaction | CAD per transaction | Parameter schedule |
| CNP uplift | Added rate for e-commerce, phone and keyed sales | Percentage points | Parameter schedule |
| Reserve rate | Share of volume held for a merchant in a risk tier | % | Parameter schedule |
| Segment | Merchant size band by annual card volume | CAD | Wharf merchant record |

## Conventions

- **Pass-through:** under interchange-plus the merchant statement shows interchange and assessments at cost. Under blended pricing they are inside a single rate, so a month with a richer card mix is less profitable for Juniper Bay and the blended rate is reviewed at renewal.
- **Debit:** domestic debit carries a flat charge per transaction in cents and no percentage, so it is excluded from the blended credit rate.
- **Rounding:** fees are calculated per transaction on the settlement file and rounded half up to the cent. Monthly totals are the sum of the rounded amounts.
- **Timing:** sales are priced on the settlement date. Chargeback fees are charged when the chargeback is received, and refunds do not return interchange.
- **Reserves:** a rolling reserve is withheld from each daily settlement and released after the review period. A merchant that moves to a lower tier has its reserve released on the next release date, not at once.
- **Small-merchant credit interchange:** eligible small merchants receive the lower credit interchange the card networks publish under the federal commitments, and Wharf applies it from the network file.

## Worked example

Illustrative values, not current parameters. One month for a small merchant with CAD 250,000 of sales: CAD 162,000 of card-present credit in 3,200 transactions, CAD 60,000 of card-not-present credit in 1,000 transactions and CAD 28,000 of debit in 1,800 transactions.

| Component | Calculation | CAD |
|---|---|---|
| Interchange, credit | 162,000 x 1.45% + 60,000 x 1.55% | 3,279.00 |
| Assessments | 222,000 x 0.12% | 266.40 |
| Margin | 222,000 x 0.30% | 666.00 |
| CNP uplift | 60,000 x 0.15% | 90.00 |
| Per-item fees | 4,200 x CAD 0.05 | 210.00 |
| Debit | 1,800 x (CAD 0.04 + CAD 0.03) | 126.00 |
| **Total fees** | | **4,637.40** |

The effective rate is 4,637.40 / 250,000 = 1.855%. If the merchant also had four chargebacks at an illustrative fee of CAD 15.00, a further CAD 60.00 would be charged. For a blended quote on credit only, the same inputs give (3,279.00 + 266.40 + 666.00 + 90.00 + 210.00) / 222,000 = 2.0322%, rounded up to 2.04%.

## Parameters

The calibrated parameters are the acquirer margin and per-item fee for each merchant segment, the card-not-present uplift, the chargeback fee, and the reserve percentage and review period for each risk tier. Current values are in the *Merchant Discount Rate and Pricing: Parameter Schedule*.

## Controls and governance

The Head of Merchant Acquiring owns the method. Pricing changes go to the Payments Risk Committee, and any concession below list follows the delegated authorities in *Merchant Services: Pricing and Risk Parameters*. Finance reconciles monthly acquiring revenue in Wharf to the general ledger, and Merchant Acquiring compares the effective rate of each large merchant with its contract quarterly. Risk tiers follow *Merchant Onboarding and Risk Review* and the Payments Risk Policy, and Fraud Operations reviews chargeback ratios monthly.

## Regulatory basis

Pricing and disclosure follow the Code of Conduct for the Credit and Debit Card Industry in Canada, which the Financial Consumer Agency of Canada administers. The code requires merchants to receive clear fee information, a notice period before changes and the right to choose which card products they accept. Card data handling follows the Payment Card Data Security Standard.

## Related documents

*Merchant Services*, *Merchant Services: Staff Operating Guide*, *Merchant Onboarding and Risk Review*, *Merchant Acquiring: Unit Overview* and *Wharf System Overview*.
