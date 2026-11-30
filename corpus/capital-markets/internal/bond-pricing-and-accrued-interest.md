---
title: "Bond Pricing, Accrued Interest and Yield"
id: bond-pricing-and-accrued-interest
division: capital-markets
classification: internal
doc_type: calculation-methodology
owner: "Head of Global Markets – Rates"
version: "2.2"
effective: 2026-03-02
review: 2027-03-02
summary: "How Juniper Bay prices Canadian bonds from yield, computes accrued interest on actual/365, and derives duration, DV01 and convexity."
systems: [crestline, clearpoint, market-data-hub]
related: [fixed-income-trading-operating-guide, rates-derivatives-operating-guide, corra-compounding, derivative-valuation-and-ipv, capital-markets-global-markets-rates-overview]
---

# Bond Pricing, Accrued Interest and Yield

## Purpose and scope

This methodology explains how Crestline converts between yield and price for fixed-rate Canadian bonds and treasury bills, how accrued interest is calculated, and how the risk measures that desks and Market Risk rely on are derived. It applies to Government of Canada bonds, provincial and agency bonds and Canadian-dollar corporate bonds traded by Global Markets – Rates and Global Markets – Credit. It uses market conventions only; no Juniper Bay parameter is involved, so there is no parameter schedule. Clearpoint uses the settlement amount produced here to confirm and settle trades, and Ticker supplies the benchmark yields.

## Formula

Step 1. Dirty price per 100 of face value, for a bond with N remaining coupons, annual coupon C and f coupons a year:

```text
w     = days from settlement to next coupon / days in the current coupon period
Dirty = sum for k = 1..N of (C/f) / (1 + y/f)^(k - 1 + w)  +  100 / (1 + y/f)^(N - 1 + w)
```

Step 2. Accrued interest on the Canadian actual/365 convention, capped at one half coupon:

```text
AI    = min( C x days since last coupon / 365 , C / f )
Clean = Dirty - AI
```

Step 3. Risk measures:

```text
Macaulay duration = sum of t_k x PV(CF_k) / Dirty     (t_k in years from settlement)
Modified duration = Macaulay / (1 + y/f)
DV01 per 100 face = Modified duration x Dirty x 0.0001
Convexity         = sum of CF_k x t_k x (t_k + 1/f) / (1 + y/f)^(k + w + 1) / Dirty
Price change      = - ModDur x Dirty x dy + 0.5 x Convexity x Dirty x dy^2
```

Treasury bills and bonds in their last coupon period use simple money-market yield instead: `Price = 100 / (1 + y x d / 365)`.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| y | Quoted yield to maturity, nominal annual | decimal | Ticker, trader input |
| C, f | Annual coupon rate and frequency (2 for semi-annual) | % and count | Crestline security master |
| N | Coupons remaining after settlement | count | Crestline |
| w | Fraction of the current period still to run | decimal | Crestline |
| d | Days in a money-market holding period | days | Crestline |
| AI | Accrued interest per 100 of face | price points | Crestline |

## Conventions

- Government of Canada, provincial and corporate bonds pay semi-annually and accrue actual/365. A half-year can be 183 or 184 days, so uncapped accrual could exceed one coupon; the cap at C/f prevents that.
- Canadian bonds settle on T+1. Money-market instruments settle T+0 or T+1 by instrument.
- Business days follow the Toronto calendar, with Montreal added for issues that specify it.
- Prices are shown to three decimals, yields to three decimals, and cash amounts to the cent. Rounding happens once, on the final cash amount.
- A zero-coupon or negative-yield input is valid; the same formulas apply.

## Worked example

Illustrative values, not current parameters. A trade done on 30 November 2026 settles on Tuesday 1 December 2026. The bond is a 3.00% semi-annual Government of Canada issue paying on 1 March and 1 September, maturing 1 March 2031. The quoted yield is 3.40% and the face amount is CAD 20,000,000.

- The last coupon was 1 September (91 days ago), the next is 1 March 2027 (90 days away), and the period has 181 days, so w = 90 / 181 = 0.49724. N = 9 coupons remain.
- Dirty price = 99.181. Accrued interest = 3.00 × 91 / 365 = 0.748, below the half coupon of 1.500. Clean price = 98.433.
- Cash: dirty CAD 19,836,189.55, accrued CAD 149,589.04, clean CAD 19,686,600.50.
- Macaulay duration is 3.989 years and modified duration 3.922. DV01 per 100 of face is 0.03890, or CAD 7,780.25 on the position. Bumping the yield by one basis point each way gives the same figure.
- Convexity is 17.97. For a 50 basis point rise the formula estimates a price change of −1.9228 against a full repricing of −1.9230.

A 91-day treasury bill at 2.60% prices at 100 / (1 + 0.026 × 91 / 365) = 99.356.

## Parameters

None. All inputs are market data or security terms. Desk risk limits that use DV01 are in the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Global Markets – Rates owns this methodology. Pricing functions in Crestline are changed through the Change Advisory Board with regression tests against the worked example above. Capital Markets Middle Office reconciles settlement amounts to Clearpoint daily, and Product Control prices marks against independent sources under *Derivative Valuation and Independent Price Verification*. Market Risk reviews DV01 and convexity outputs for new instrument types before they are traded.

## Regulatory basis

Canadian conventions follow the Department of Finance securities technical guide and industry trading conventions. The move to T+1 settlement for Canadian bonds and equities took effect on 27 May 2024. Risk measures feed market risk reporting under OSFI's Capital Adequacy Requirements; this document does not restate those rules.

## Related documents

*Fixed Income Sales and Trading: Staff Operating Guide*, *Interest Rate Derivatives: Staff Operating Guide*, *CORRA Compounded in Arrears*, *Derivative Valuation and Independent Price Verification*.
