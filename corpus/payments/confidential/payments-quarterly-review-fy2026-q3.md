---
title: "Payments Quarterly Business Review – FY2026 Q3"
id: payments-quarterly-review-fy2026-q3
division: payments
classification: "confidential:payments"
doc_type: quarterly-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-09-08
summary: "Payments results for fiscal Q3 2026 (May to July 2026) against plan, with KPIs, risk and control issues and actions."
systems: [current, rtr-gateway, breakwater, beacon, switchyard]
related: [payments-quarterly-review-fy2026-q2, payments-quarterly-review-fy2026-q4, payments-incident-review-03, payments-incident-review-04, payments-risk-committee-minutes-2026-09]
---

# Payments Quarterly Business Review – FY2026 Q3

## Summary

Q3 revenue was CAD 142.1 million against a plan of CAD 141.0 million, 0.8 percent ahead. Operating expense was CAD 102.4 million, on plan. Pre-tax income was CAD 39.7 million. Year-to-date revenue is CAD 418.8 million. Two incidents in the quarter, one on the Real-Time Rail and one on sanctions list processing, drew Payments Risk Committee attention.

## Results and KPIs

| Measure | Q3 actual | Q3 plan |
|---|---|---|
| Revenue | CAD 142.1 million | CAD 141.0 million |
| Operating expense | CAD 102.4 million | CAD 102.4 million |
| Real-Time Rail payments | 32.6 million | 31.0 million |
| Wire straight-through rate | 96.2 percent | 96.0 percent |
| Fraud loss, basis points of payment value | 3.3 | 3.3 |
| Wire fraud review false-positive rate | 19.6 percent | 20.0 percent |

The false-positive rate on wire review fell below the 20 percent or less target for the first time, helped by the May tuning change. Real-Time Rail volume is now 5.0 percent above plan year to date.

## Risk and control issues

1. **Real-Time Rail connectivity loss** in June caused declined payments for about an hour. See *Payments Incident Review: Real-Time Rail Connectivity Loss After Network Change*.
2. **Sanctions list delay.** The Canadian consolidated list update in July was applied after the required window because of a parsing failure in Breakwater. See *Payments Incident Review: Sanctions List Update Delay*. All open payments were re-screened and none was released in error.
3. **Third-party risk.** The merchant acquiring platform vendor delivered its annual assurance report late; the Third-Party Risk Management Policy review is open.
4. **Fraud model refresh** moved from green to amber after validation findings. See *Fraud Model Refresh: Steering Committee Status Report*.

## Business highlights

- Real-Time Rail passed 10 million payments in a single month for the first time.
- Merchant Acquiring signed a national restaurant group.
- The first second-site failover test of Current passed with a recovery time inside objective.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add a network-change check to the Real-Time Rail change calendar | Head of Real-Time Payments | 2026-09-30 |
| Add a list-parsing canary and fallback to Breakwater | Head of Sanctions Screening Operations | 2026-09-30 |
| Close validation findings on fraud models | Head of Fraud Operations | 2026-10-31 |
| Obtain the late assurance report and file the review | Head of Merchant Acquiring | 2026-09-15 |
