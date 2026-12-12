---
title: "Derivative Valuation and Independent Price Verification: Parameter Schedule"
id: derivative-valuation-and-ipv-parameters
division: capital-markets
classification: confidential:capital-markets
doc_type: parameter-schedule
owner: "Head of Capital Markets Middle Office"
version: "2.1"
effective: 2026-05-04
review: 2027-05-04
summary: "Current IPV tolerances by product, escalation thresholds and review frequency for valuation testing, with a worked example."
systems: [crestline, market-data-hub]
policies: [market-risk-policy]
refers_to: [derivative-valuation-and-ipv]
related: [market-risk-policy-limits-schedule, trading-limits-policy-limits-schedule, cm-risk-committee-terms-of-reference, rates-derivatives-pricing-and-parameters]
supersedes: [derivative-valuation-and-ipv-parameters-v1]
---

# Derivative Valuation and Independent Price Verification: Parameter Schedule

## Purpose

This schedule holds the current tolerances and escalation thresholds used by Capital Markets Middle Office when it compares desk marks with independent prices under *Derivative Valuation and Independent Price Verification*. The tolerances sit inside the whole-bank limits in the *Market Risk Policy: Limits and Delegated Authorities Schedule*. Desk limits are held in the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Tolerances by product

A difference larger than the tolerance is a breach. Differences are measured in the unit the market quotes.

| Product class | Tolerance | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Government of Canada bonds | 0.8 basis points of yield | 2026-05-04 | 1.0 basis point | Valuation Committee | Liquid market with tight consensus pricing |
| Provincial and investment-grade corporate bonds | 6 basis points of yield | 2026-05-04 | 8 basis points | Valuation Committee | Consensus services now cover more issues |
| High-yield bonds | 35 basis points of yield | 2026-05-04 | 35 basis points | Valuation Committee | Unchanged; dealer quotes remain dispersed |
| Vanilla CAD and USD swaps, par rate | 1.15 basis points | 2026-05-04 | 1.5 basis points | Valuation Committee | OIS curve quotes are available daily |
| FX spot and forwards | 3.2 pips | 2026-05-04 | 4.0 pips | Valuation Committee | Reference rates available at the close |
| Swaption volatility | 0.75 volatility points | 2026-05-04 | 1.0 volatility point | Valuation Committee | Wider quote coverage |

## Escalation thresholds

| Measure | Threshold | Effective | Previous value | Approved by | Action |
|---|---|---|---|---|---|
| Aggregate absolute variance of breaches, per desk, per test | CAD 268,500 | 2026-05-04 | CAD 250,000 | Chief Risk Officer | Same-day report to the Head of Capital Markets Middle Office and the Head of Market Risk |
| Single position variance | CAD 95,000 | 2026-05-04 | CAD 120,000 | Chief Risk Officer | Quote re-collected within one business day |
| Day-one profit on a Level 3 position deferred above | CAD 0.45 million | 2026-05-04 | CAD 0.5 million | Valuation Committee | Deferred and amortized until inputs become observable |

Review frequency: Government of Canada bonds and FX spot are tested daily, other bonds and forwards weekly, and swaps and swaptions monthly unless the desk is above 85 percent of its DV01 or vega limit, in which case the test is weekly.

## Review triggers

The schedule is reviewed ahead of its date when the Valuation Committee records three consecutive months in which more than 12 percent of tested positions breach their tolerance, when a new product class is approved by the New Product Approval Committee, or when the independent price source for a class changes. Changes need Chief Risk Officer approval for escalation thresholds and Valuation Committee approval for tolerances; both are noted by the Capital Markets Risk Committee.

## Worked example with current values

The five-year swap used in the methodology has a desk par rate of 2.9882% and an independent consensus of 2.9757%. DV01 is CAD 45,978.

- The difference is 1.25 basis points, above the 1.15 basis point tolerance for vanilla swaps, so the position is a breach.
- The variance is 1.25 × 45,978 = CAD 57,473. That is below the single-position threshold of CAD 95,000, so no individual escalation is needed.
- The same desk has other breached positions in the test totalling CAD 214,600 of variance. The aggregate is 57,473 + 214,600 = CAD 272,073, above the aggregate threshold of CAD 268,500, so the result is reported the same day to the Head of Capital Markets Middle Office and the Head of Market Risk.
