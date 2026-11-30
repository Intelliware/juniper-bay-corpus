---
title: "Daily Curve Validation and Independent Price Verification Procedure for Rates"
id: capital-markets-global-markets-rates-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Global Markets – Rates"
version: "1.3"
effective: 2026-02-23
review: 2027-02-23
summary: "How the Rates desk and the Middle Office validate yield curves and marks each day before P&L is signed off."
systems: [crestline, market-data-hub, meridian-risk]
products: [rates-derivatives, fixed-income-trading]
policies: [trading-limits-policy, data-governance-policy]
related: [capital-markets-global-markets-rates-overview, capital-markets-capital-markets-middle-office-overview, crestline-runbook, rates-derivatives-operating-guide]
---

# Daily Curve Validation and Independent Price Verification Procedure for Rates

## Purpose and scope

This procedure sets out how yield curves, volatility surfaces and trade marks used by Global Markets – Rates are validated each business day, so that P&L, risk and limit reports are based on reliable prices. It applies to the Rates desk, the Capital Markets Middle Office and Finance product control.

## Roles

| Role | Responsibility |
|---|---|
| Rates desk head | Owns the marks and signs the daily curve attestation |
| Rates trader on curve duty | Reviews curve moves and overrides |
| Middle Office valuation analyst | Runs independent checks and records exceptions |
| Finance product control | Performs independent price verification for fair value |
| Market Risk | Reviews curve changes that affect limit usage |

## Procedure

1. **Load.** At 07:30 Eastern, Ticker publishes curve inputs (government yields, swap rates, futures, volatility quotes) and Crestline builds the curves.
2. **Compare.** The valuation analyst compares each curve point with the prior day and with at least two independent sources in Ticker. Moves above the tolerance set by Market Risk are flagged.
3. **Investigate.** The trader on curve duty confirms the cause of each flagged move (market event, stale quote, bad tick) and records it in the exception log in Crestline.
4. **Override.** An override of an input is permitted only with the desk head's approval, and the override is time-limited and visible in the Crestline audit trail.
5. **Verify.** Finance product control compares trade-level marks against independent prices and reports differences above threshold.
6. **Attest.** By 17:00 Eastern the desk head signs the curve attestation in Crestline. Market Risk sees the final curves in Meridian.
7. **Escalate.** Unresolved differences go to the Head of Capital Markets Middle Office and Market Risk before P&L is released.

## Controls

- Segregation: no trader may approve an override of a curve they own.
- Dual review of any curve that has been overridden for more than two consecutive days.
- Monthly report of exceptions to the Capital Markets Risk Committee.

## Records

The exception log, attestation and overrides are kept for the retention period in the *Records Management and Retention Policy*.
