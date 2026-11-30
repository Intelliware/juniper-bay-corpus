---
title: "Daily Margin Call and Client Position Financing Procedure"
id: capital-markets-prime-services-and-securities-lending-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Prime Services and Securities Lending"
version: "1.0"
effective: 2026-06-08
review: 2027-06-08
summary: "The daily cycle for calculating, issuing and following up margin calls on prime brokerage clients."
systems: [collateral-mgmt, custody-hub, clearpoint, crestline]
products: [prime-brokerage]
policies: [trading-limits-policy, wholesale-credit-policy]
related: [capital-markets-prime-services-and-securities-lending-overview, prime-brokerage-operating-guide, prime-brokerage-product-sheet, custody-hub-runbook]
---

# Daily Margin Call and Client Position Financing Procedure

## Purpose and scope

This procedure covers the daily calculation and issuing of margin calls on prime brokerage clients, the follow-up of unmet calls and the treatment of client positions that exceed financing parameters. The margin rates, call deadlines and exposure limits are in the confidential *Prime Services: Pricing and Risk Parameters*.

## Roles

Prime financing and margin analysts, the Head of Prime Services and Securities Lending, Wholesale Credit Risk, Market Risk and Prime operations.

## Procedure

1. **Position load.** After the overnight batch, Margin Call loads positions and prices from Custody Hub, Clearpoint and Ticker. Analysts check that all accounts have loaded.
2. **Calculate.** Margin Call calculates each client's requirement against house margin rates, concentration add-ons and collateral eligibility.
3. **Review.** An analyst reviews accounts where margin moved sharply, where prices are stale or where concentration rules apply. Any manual override is approved by a second analyst and logged.
4. **Issue.** Margin calls are issued by the call deadline in the parameters document, by email and the client portal. The call states the amount, the due time and acceptable collateral.
5. **Track.** Analysts record receipt. A call that is not met by the due time is escalated to the Head of Prime Services and Securities Lending and Wholesale Credit Risk.
6. **Enforce.** If a call remains unmet, the Head of Prime Services and Securities Lending may, with credit approval and legal advice, reduce positions under the prime agreement. The client is informed before action unless the agreement permits immediate liquidation.
7. **Escalate.** Clients with repeated missed calls are moved to a stricter regime, and a summary goes to the Capital Markets Risk Committee.
8. **Reconcile.** Prime operations reconcile cash and collateral movements to Custody Hub and Anchor.

## Controls and records

Dual approval of overrides, daily exception report, reconciliation sign-off and retention of calls and client correspondence under the *Records Management and Retention Policy*.
