---
title: "Rewards Points Adjustments and Redemption Exceptions"
id: sop-rewards-adjustments
division: retail
classification: internal
doc_type: sop
owner: "Head of Card Services"
version: "1.2"
effective: 2026-07-06
review: 2027-07-06
summary: "How missing-points claims, goodwill points, fraud reversals and redemption exceptions are handled in Rewards Ledger and reconciled to the liability each month."
systems: [rewards-ledger]
products: [travel-rewards-card, cash-back-card]
policies: [fair-treatment, fraud-mgmt-policy]
refers_to: [rewards-points-accrual, rewards-points-accrual-parameters]
related: [travel-rewards-card-operating-guide, travel-rewards-card-pricing-and-parameters, cash-back-card-pricing-and-parameters, sop-card-interest-reversal]
---

# Rewards Points Adjustments and Redemption Exceptions

## Purpose

Points are a liability on the Bank's books and an asset in the client's eyes. This procedure sets out how staff correct a client's balance when points are missing, grant goodwill points, remove points linked to fraud and deal with redemptions that failed, and how the whole ledger is reconciled each month.

## Scope

Points and cash-back balances held in Rewards Ledger for personal cards. It does not cover how points are earned in the first place, which is set out in *Card Rewards Points Accrual and Liability*.

## Roles

| Role | Responsibility |
|---|---|
| Rewards Service Agent | Takes missing-points and redemption queries, posts small adjustments |
| Rewards Team Lead | Approves larger adjustments and goodwill grants |
| Fraud Analyst | Requests point reversals tied to fraud |
| Rewards Finance Analyst | Reconciles the ledger to the liability each month |
| Head of Card Services | Signs the monthly reconciliation |

## Trigger and frequency

A client query, a fraud case outcome, or a partner fulfilment failure. The reconciliation runs on the third business day after each month end.

## Before you start

You need Rewards Ledger access at your role level, the transaction history in Cardinal and the earn rules for the client's card. Authority limits for each role are in *Card Rewards Points Accrual and Liability: Parameter Schedule* and the card parameter documents; do not agree an amount above your limit.

## Procedure

1. **Understand the claim.** The Rewards Service Agent confirms which transaction, date and merchant the client says should have earned points.
2. **Check the earn.** In Rewards Ledger, compare the transaction to the earn rules: eligible category, posting date, any promotion in force, and any cap already reached. Most claims end here with an explanation.
3. **Look for a posting delay.** If the transaction posted recently, tell the client the typical posting lag and set a follow-up. Do not adjust before the lag has passed.
4. **Post a missing-points correction.** If points are owed, post an adjustment with the reason code Missing Earn and the Cardinal transaction reference. The Ledger rejects a correction without a transaction reference.
5. **Goodwill.** For goodwill the agent may post up to its authority; larger amounts go to the Rewards Team Lead. Goodwill is recorded with its own code and never to correct an earn error.
6. **Fraud reversal.** When a transaction is confirmed fraudulent and reversed in Cardinal, the Fraud Analyst submits a points reversal. Rewards Ledger removes the points earned. If the client has already redeemed them, the balance may go negative and is recovered from future earn; no demand is made.
7. **Redemption failure.** If a redemption fails at the partner, the agent checks the fulfilment status. A failed redemption returns the points the same day; a partial one is reviewed by the Team Lead.
8. **Expired points.** Requests to restore expired points are approved only by the Team Lead and only for a Bank error or documented hardship.
9. **Confirm to the client.** Tell the client the balance after the adjustment.
10. **Monthly reconciliation.** The Rewards Finance Analyst reconciles total points outstanding in Rewards Ledger to the liability booked in Anchor, lists adjustments by code and value, and investigates any difference. The Head of Card Services signs.

## Controls

- Adjustments in the Ledger need a reason code and a source reference.
- Maker-checker on any adjustment above the agent limit and on any bulk adjustment file.
- A weekly report of goodwill by agent to catch concentration.
- Reconciliation differences are cleared before sign-off or reported with an explanation.

## Exceptions and escalation

A suspected pattern of claims, for example repeated missing-points claims from one client or one agent, is referred to Fraud Operations. A systemic earn error found in several accounts goes to the Head of Card Services, who authorizes a bulk correction file prepared by the Finance Analyst and checked by a second person.

## Records

Claims, adjustments, approvals and reconciliations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Missing-points claims answered on first contact where possible and resolved within five business days. Measures: adjustments by code, goodwill spend, reconciliation breaks and days to resolve.

## Related documents

*Card Rewards Points Accrual and Liability* and its *Parameter Schedule*; *Travel Rewards Card: Staff Operating Guide*; *Interest and Fee Reversal Requests*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.1 | 2025-11-03 | Negative balance recovery rule | Head of Card Services |
| 1.2 | 2026-07-06 | Reconciliation moved to third business day | Head of Card Services |
