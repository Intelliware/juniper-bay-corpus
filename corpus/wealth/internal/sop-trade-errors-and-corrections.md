---
title: "Trade Error Correction"
id: sop-trade-errors-and-corrections
division: wealth
classification: internal
doc_type: sop
owner: "Head of Full-Service Brokerage"
version: "1.7"
effective: 2026-02-16
review: 2027-02-16
summary: "How trade errors are identified, booked to the error account, corrected, made good to clients, reported and analysed for root cause."
systems: [ballast, quay]
policies: [suitability-standard, conflicts-of-interest]
related: [full-service-brokerage-operating-guide, wealth-full-service-brokerage-procedure, ciro-rules-compliance-mapping, conflicts-of-interest]
---

# Trade Error Correction

## Purpose

When a trade is entered, allocated or settled wrongly, the client must not bear the loss and the firm must not hide it. This procedure sets out how errors are found, fixed in the error account, reported and learned from.

## Scope

Orders handled by advisors, trading desks and Direct Investing in Ballast and Quay: wrong security, side, quantity, account or price, missed or duplicate orders, and incorrect allocation of block trades. Errors in mutual fund NAV are handled in *Daily NAV Oversight and NAV Error Correction*.

## Roles

| Role | Responsibility |
|---|---|
| Trader or Advisor | Reports an error immediately when it is found |
| Trade Support Analyst | Investigates, determines the facts and fixes |
| Trading Supervisor | Approves error account use and client make-whole |
| Wealth Compliance Officer | Reviews each error for conduct and reportability |
| Head of Full-Service Brokerage | Owns the procedure; reviews the monthly error report |
| Finance | Records losses and gains in the error account |

## Trigger and frequency

Any suspected error found by an employee, a client, a confirmation review or the end-of-day exceptions report. Errors are reported within the same business day.

## Before you start

The order ticket, the time-stamped audit trail from Quay, the client instructions, and the market data for the time of the order.

## Procedure

1. **Report.** The person finding the error tells the Trade Support Analyst and the Trading Supervisor at once, and does not trade further to cover it unless instructed.
2. **Log.** The Analyst opens an incident in Ballast with the account, security, time, quantity and what was intended.
3. **Establish the facts.** The Analyst reconstructs the order from the audit trail and the client's instruction, and decides whether it is an error of the firm or a client mistake. A client mistake is not an error account item.
4. **Correct the client account.** If the firm made the error, the Analyst cancels or corrects the trade so the client is in the position they would have been in without the error. The correction is made at the earliest practicable time.
5. **Use the error account.** The position the firm now holds is booked to the error account. The Supervisor decides when to liquidate it, to limit further loss, and no position is moved into a client account to cover a loss.
6. **Make the client whole.** If the client suffered a loss, the firm pays the difference. The client keeps any gain unless policy treats it differently. Payments and the calculation are approved by the Trading Supervisor and the Head of Full-Service Brokerage above their limit.
7. **Tell the client.** The Advisor tells the client about the error and the outcome in plain words, and a written confirmation is sent the same day for any correction affecting the client's position.
8. **Review conduct.** The Compliance Officer reviews each error for patterns, supervision and whether a regulatory reporting duty applies, and for any personal benefit by a trader, which is a breach of the *Conflicts of Interest Policy*.
9. **Reconcile.** Finance reconciles the error account to Anchor daily and reviews open positions at day end.
10. **Find the root cause.** Within ten business days the Analyst records the cause: manual keying, system defect, communication, or control gap, and the corrective action with owner and date.
11. **Report.** The monthly trade error report goes to the Head of Full-Service Brokerage and the Wealth Investment Committee, with counts, gross loss, net loss and root cause.

## Controls

- Error account trades are authorised by the Supervisor only.
- Pre-trade checks in Quay for size and price reasonability reduce keying errors.
- Daily end-of-day review of unmatched orders.
- Quarterly independent review of the error account by Internal Audit sampling.

## Exceptions and escalation

An error with a client loss above the Supervisor's limit, or one that suggests intent or system failure, goes to the Head of Full-Service Brokerage, Wealth Compliance and, where relevant, Technology incident management the same day.

## Records

Incident logs, audit trails, client communications and calculations are retained in Ballast and Archive Bay under the *Records Management and Retention Policy*, as securities records.

## Service levels and measures

Errors reported same day; client made whole within five business days; error account positions closed within the trading day; gross and net error loss against tolerance.

## Related documents

*Full-Service Brokerage Account: Staff Operating Guide*; *Full-Service Brokerage: Unit Overview*; *Conflicts of Interest Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.6 | 2025-02-17 | Conduct review step | Head of Full-Service Brokerage |
| 1.7 | 2026-02-16 | Root cause deadline set | Head of Full-Service Brokerage |
