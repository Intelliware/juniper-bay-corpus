---
title: "Derivative Valuation and Independent Price Verification: Parameter Schedule (superseded)"
id: derivative-valuation-and-ipv-parameters-v1
division: capital-markets
classification: confidential:capital-markets
doc_type: parameter-schedule
owner: "Head of Capital Markets Middle Office"
version: "2.0"
effective: 2025-11-03
review: 2026-05-04
summary: "Superseded version of the Derivative Valuation and Independent Price Verification: Parameter Schedule, in force from 2025-11-03 until 2026-05-04."
systems: [crestline, market-data-hub]
policies: [market-risk-policy]
refers_to: [derivative-valuation-and-ipv-parameters, derivative-valuation-and-ipv]
related: [derivative-valuation-and-ipv-parameters, market-risk-policy-limits-schedule, trading-limits-policy-limits-schedule, cm-risk-committee-terms-of-reference]
superseded_by: derivative-valuation-and-ipv-parameters
---

# Derivative Valuation and Independent Price Verification: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-11-03 until 2026-05-04. It was replaced by the *Derivative Valuation and Independent Price Verification: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-05-04. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the tolerances and escalation thresholds used by Capital Markets Middle Office when it compares desk marks with independent prices under *Derivative Valuation and Independent Price Verification*. The tolerances sit inside the whole-bank limits in the *Market Risk Policy: Limits and Delegated Authorities Schedule*. Desk limits are held in the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Tolerances by product

A difference larger than the tolerance is a breach. Differences are measured in the unit the market quotes.

| Product class | Tolerance | Effective | Approved by |
|---|---|---|---|
| Government of Canada bonds | 1.0 basis points of yield | 2025-11-03 | Valuation Committee |
| Provincial and investment-grade corporate bonds | 8 basis points of yield | 2025-11-03 | Valuation Committee |
| High-yield bonds | 35 basis points of yield | 2025-11-03 | Valuation Committee |
| Vanilla CAD and USD swaps, par rate | 1.5 basis points | 2025-11-03 | Valuation Committee |
| FX spot and forwards | 4.0 pips | 2025-11-03 | Valuation Committee |
| Swaption volatility | 1.0 volatility points | 2025-11-03 | Valuation Committee |

## Escalation thresholds

| Measure | Threshold | Effective | Approved by | Action |
|---|---|---|---|---|
| Aggregate absolute variance of breaches, per desk, per test | CAD 250,000 | 2025-11-03 | Chief Risk Officer | Same-day report to the Head of Capital Markets Middle Office and the Head of Market Risk |
| Single position variance | CAD 120,000 | 2025-11-03 | Chief Risk Officer | Quote re-collected within one business day |
| Day-one profit on a Level 3 position deferred above | CAD 0.5 million | 2025-11-03 | Valuation Committee | Deferred and amortized until inputs become observable |

Review frequency: Government of Canada bonds and FX spot are tested daily, other bonds and forwards weekly, and swaps and swaptions monthly unless the desk is above 85 percent of its DV01 or vega limit, in which case the test is weekly.

## Review triggers

The schedule is reviewed ahead of its date when the Valuation Committee records three consecutive months in which more than 12 percent of tested positions breach their tolerance, when a new product class is approved by the New Product Approval Committee, or when the independent price source for a class changes. Changes need Chief Risk Officer approval for escalation thresholds and Valuation Committee approval for tolerances; both are noted by the Capital Markets Risk Committee.
