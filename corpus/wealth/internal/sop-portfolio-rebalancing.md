---
title: "Managed Portfolio Rebalancing"
id: sop-portfolio-rebalancing
division: wealth
classification: internal
doc_type: sop
owner: "Head of Juniper Bay Asset Management"
version: "1.5"
effective: 2026-08-03
review: 2027-08-03
summary: "How drift from target is monitored for managed portfolios, rebalancing triggers applied, tax-aware trades generated and post-trade checks completed."
systems: [tiller, galleon]
policies: [suitability-standard, conflicts-of-interest]
refers_to: [investment-performance-calculation, investment-performance-calculation-parameters]
related: [harbour-balanced-operating-guide, wealth-juniper-bay-asset-management-procedure, sop-fund-nav-oversight, wealth-investment-committee-terms-of-reference]
---

# Managed Portfolio Rebalancing

## Purpose

A managed portfolio is built to hold a target mix of assets. As markets move the mix drifts, and the manager must bring it back without creating unnecessary tax or trading cost. This procedure explains how drift is monitored, when a rebalance is triggered, how trades are generated and how the result is checked.

## Scope

Harbour managed portfolios and discretionary accounts run in Tiller, with orders routed through Galleon. Funds managed by Juniper Bay Asset Management have their own portfolio manager mandates and are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Portfolio Analyst | Reviews drift, prepares the rebalance |
| Portfolio Manager | Approves the trade list and any discretion |
| Trader | Executes through Galleon |
| Investment Compliance Officer | Pre- and post-trade rules, fair allocation |
| Wealth Investment Committee | Sets model portfolios and tolerance bands |
| Head of Juniper Bay Asset Management | Owns the procedure |

## Trigger and frequency

Drift is checked daily in Tiller. A rebalance is triggered when an asset class is outside its tolerance band, at the scheduled quarterly review, when the Wealth Investment Committee changes a model, or after a large client cash flow.

## Before you start

The current model portfolios and bands approved by the Wealth Investment Committee, each account's tax status (registered or taxable) and realised gains, restrictions on the account and cash needs.

## Procedure

1. **Run the drift report.** Each morning the Portfolio Analyst runs the Tiller drift report. It shows each account's weights against the model and the size of the deviation.
2. **Identify triggers.** The Analyst lists accounts breaching the band, those due at the quarterly review and those with large cash.
3. **Check restrictions.** For each account the Analyst reviews client restrictions (excluded securities, a requested lock, a pending withdrawal) and the Know Your Client risk profile in Compass, ensuring the model still fits.
4. **Use cash first.** Where the account holds cash or income, it is directed to underweight assets before any sale is considered, subject to cash needs.
5. **Choose the trades.** Tiller generates trades to bring the account back toward target. For taxable accounts the tax-aware setting uses highest-cost lots first, avoids selling for a short-term gain where a lower-tax alternative exists, and checks for superficial losses before harvesting a loss. Registered accounts are rebalanced without tax considerations.
6. **Apply thresholds.** Trades smaller than the minimum trade size are dropped and the account may be left slightly off target. A full rebalance to target is made at the quarterly review.
7. **Approve the list.** The Portfolio Manager reviews the trade list and exceptions, including any manual changes. An override of the tax-aware rule is recorded with the reason.
8. **Pre-trade checks.** Galleon runs compliance rules: concentration, restricted lists, liquidity and mandate. A failed rule stops the order until the Compliance Officer clears it.
9. **Execute.** The Trader sends orders in blocks, and allocates the fills fairly across accounts at the average price, as set out in the allocation policy. Tiller receives the executions and the settlement is handled by Ballast.
10. **Post-trade review.** The Analyst checks that accounts are within bands, that the intended tax result was achieved and that cash is positive. Any account still out of band is investigated.
11. **Report.** The monthly rebalancing report goes to the Wealth Investment Committee: number of accounts rebalanced, tracking error against model and the effect on returns.

## Controls

- Allocation of fills is automatic and never selective; manual reallocation needs Compliance approval.
- Maker-checker on trade lists and overrides.
- Daily reconciliation of Tiller positions to Ballast.
- Quarterly review by Compliance of fairness across accounts.

## Exceptions and escalation

A rebalance that cannot be completed because a market is closed or a security is suspended is reported to the Portfolio Manager, who decides to wait, substitute or inform the client. A systemic fault in trade generation stops all rebalancing and goes to the Head of Juniper Bay Asset Management.

## Records

Drift reports, trade lists, overrides and allocation records are retained in Tiller, Galleon and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Accounts out of band by more than one day; tracking error against model; percentage of taxable rebalances with tax-aware trades; trade errors per 10,000 orders.

## Related documents

*Harbour Balanced: Staff Operating Guide*; *Juniper Bay Asset Management: Unit Overview*; *Wealth Investment Committee: Terms of Reference*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2025-08-04 | Superficial loss check | Head of Juniper Bay Asset Management |
| 1.5 | 2026-08-03 | Minimum trade size rule | Head of Juniper Bay Asset Management |
