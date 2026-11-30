---
title: "Counterparty Credit Exposure and SA-CCR"
id: counterparty-credit-exposure
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Wholesale Credit Risk"
version: "3.3"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay measures derivative counterparty exposure with SA-CCR, applies netting and collateral, monitors potential future exposure limits and calculates CVA capital."
systems: [meridian-risk, collateral-mgmt]
policies: [wholesale-credit-policy]
refers_to: [counterparty-credit-exposure-parameters]
related: [sop-counterparty-limit-monitoring, wholesale-credit-policy-limits-schedule, market-risk-var-and-es, risk-wholesale-credit-risk-procedure, meridian-risk-system-overview]
---

# Counterparty Credit Exposure and SA-CCR

## Purpose and scope

This methodology explains how Wholesale Credit Risk measures the credit exposure that Juniper Bay has to derivative and securities financing counterparties, and how Capital Markets and Corporate Treasury trades are measured against counterparty limits. It covers exposure at default (EAD) for regulatory capital under the standardized approach for counterparty credit risk (SA-CCR), the internal potential future exposure (PFE) used for limits, and the credit valuation adjustment (CVA) capital charge. Meridian runs the calculation and Margin Call supplies collateral and margin data.

## Formula

```text
Step 1  Replacement cost:   Unmargined:  RC = max(V − C, 0)
                            Margined:    RC = max(V − C, TH + MTA − NICA, 0)
Step 2  Trade add-on:       AddOn_trade = SF × delta × d × MF
          d (adjusted notional, interest rate) = notional × SD,   SD = (e^(−0.05 × S) − e^(−0.05 × E)) / 0.05
          MF unmargined = √( min(M, 1 year) / 1 year );   MF margined = 1.5 × √( MPOR / 1 year )
Step 3  Aggregation:        interest rate hedging set: AddOn = SF × √( D1² + D2² + D3² + 1.4×D1×D2 + 1.4×D2×D3 + 0.6×D1×D3 )
                            (D1, D2, D3 = effective notionals in maturity buckets under 1 year, 1 to 5 years, over 5 years)
                            AddOn_aggregate = sum over asset classes of the hedging set add-ons
Step 4  Multiplier:         multiplier = min{ 1 ; 0.05 + 0.95 × e^( (V − C) / (2 × 0.95 × AddOn_aggregate) ) }
Step 5  EAD:                EAD = 1.4 × ( RC + multiplier × AddOn_aggregate )
Step 6  CVA (basic, reduced):  SCVA_c = (1 / 1.4) × RW_c × Σ over netting sets of ( M × EAD × DF ),   DF = (1 − e^(−0.05 × M)) / (0.05 × M)
                            K_reduced = √( (0.5 × Σ SCVA_c)² + 0.75 × Σ SCVA_c² );   CVA capital K = DS × K_reduced;   CVA RWA = 12.5 × K
```

The factor 1.4 (alpha) and the supervisory factors SF, deltas and correlations are set by OSFI in CAR. DS is the discount scalar for the reduced basic approach. PFE for limits is the 97.5th percentile of simulated future exposure, not the SA-CCR add-on.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| V | Net mark-to-market of the netting set | CAD | Meridian |
| C | Haircut collateral held, net of collateral posted | CAD | Margin Call |
| TH, MTA, NICA | Threshold, minimum transfer amount, net independent collateral amount | CAD | Margin Call |
| SF | Supervisory factor for the asset class | Decimal | OSFI CAR |
| delta | Supervisory delta (long or short, plus or minus 1 for linear trades) | Decimal | Meridian |
| MPOR | Margin period of risk | Business days | Margin Call |
| RW_c | Counterparty risk weight for CVA | Decimal | OSFI CAR |

## Conventions

- Netting applies only within a legally enforceable netting agreement supported by a legal opinion; otherwise each trade is its own netting set.
- Exposure is calculated daily after the market close and amounts are in CAD millions in reports, converted at the Bank of Canada rate.
- Collateral is valued daily with the haircuts set by Market Risk and reviewed quarterly. Collateral issued by the counterparty or a related party is given no credit where the exposure is wrong-way.
- Exposure is floored at zero for each netting set. Trade-level add-ons can be negative only through hedging set aggregation.
- MPOR is at least 10 business days for margined derivatives and 5 for securities financing.

## Worked example

Illustrative values, not current parameters. Amounts in CAD millions.

An unmargined netting set holds a 5-year receive-fixed swap on notional 100, an 8-year pay-fixed swap on notional 60 and a 6-month foreign exchange forward with adjusted notional 25. V = 2.1 and C = 0.5. Supervisory factors: interest rate 0.5%, FX 4%.

1. d(swap 1) = 100 × 4.4240 = 442.40; d(swap 2) = 60 × 6.5936 = 395.62. Both maturities exceed one year, so MF = 1.
2. D2 = +442.40 (1 to 5 years), D3 = −395.62 (over 5 years), D1 = 0. √(D2² + D3² + 1.4 × D2 × D3) = 327.41, so the interest rate add-on is 0.5% × 327.41 = 1.637.
3. FX add-on = 4% × 25 × √0.5 = 0.707. AddOn_aggregate = 2.344.
4. RC = 2.1 − 0.5 = 1.6. Since V − C is positive the multiplier is 1.
5. EAD = 1.4 × (1.6 + 2.344) = CAD 5.52 million.

If the same set were out of the money (V = −3.0, C = 0), RC = 0 and the multiplier = 0.05 + 0.95 × e^(−3.0 / (2 × 0.95 × 2.344)) = 0.5344. EAD = 1.4 × 0.5344 × 2.344 = CAD 1.75 million.

CVA with two counterparties: counterparty 1 has risk weight 5% and one netting set (M = 5, EAD 12.0); counterparty 2 has 3% and (M = 3, EAD 8.0). SCVA_1 = 1.896 and SCVA_2 = 0.478. K_reduced = √((0.5 × 2.374)² + 0.75 × (1.896² + 0.478²)) = 2.068; with DS 0.65, K = 1.344 and CVA RWA = 16.80.

## Parameters

The calibrated inputs are the internal collateral haircuts, the wrong-way risk triggers and multiplier, the limit utilization early warning and the recovery assumption used in pricing CVA. Current values are in the *Counterparty Credit Exposure and SA-CCR: Parameter Schedule*. PFE limits by counterparty rating are in the *Wholesale Credit Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Wholesale Credit Risk owns the method; Market Risk owns the exposure simulation. Model Risk Management validates the PFE model each year. Exposure above an early warning level is escalated under *Counterparty Limit Monitoring*. Disputed margin calls older than a set number of business days go to the Head of Wholesale Credit Risk. Margin Call and Meridian positions are reconciled daily.

## Regulatory basis

OSFI's CAR chapters on counterparty credit risk and CVA set the SA-CCR formulas, supervisory factors, MPOR floors and the basic and standardized CVA approaches. This document is not regulatory guidance.

## Related documents

*Counterparty Limit Monitoring*, *Wholesale Credit Policy: Limits and Delegated Authorities Schedule*, *Value at Risk, Stressed VaR and Expected Shortfall*, *Meridian System Overview*.
