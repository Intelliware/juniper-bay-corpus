---
title: "Card Rewards Points Accrual and Liability"
id: rewards-points-accrual
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Card Services"
version: "1.6"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay earns and reverses card rewards points and cash back, estimates breakage and measures the rewards liability and deferred revenue under IFRS 15."
systems: [rewards-ledger, cardinal]
policies: [accounting-policy-manual]
products: [travel-rewards-card, cash-back-card]
refers_to: [rewards-points-accrual-parameters, travel-rewards-card-pricing-and-parameters, cash-back-card-pricing-and-parameters]
related: [sop-rewards-adjustments, travel-rewards-card-operating-guide, cash-back-card-operating-guide, travel-rewards-card-product-sheet, credit-card-operating-guide]
---

# Card Rewards Points Accrual and Liability

## Purpose and scope

This methodology sets out how the Rewards Ledger and Cardinal calculate the points and cash back a cardholder earns, how returns and bonuses are treated, and how Finance measures the rewards liability and the related deferred revenue under IFRS 15. It covers the Travel Rewards Card, which earns points, and the Cash Back Card, which earns cash back that the Rewards Ledger carries as a cash balance. Card Services, Finance, rewards operations and the disclosure team rely on it.

## Formula

```text
Step 1  Points on a purchase       Points = floor(Eligible spend × earn rate by category)
Step 2  Cash back on a purchase    CB = base rate × spend + (bonus rate − base rate) × min(bonus-category spend, cap remaining)
Step 3  Return                     Points reversed = refund × earn rate of the original purchase category
Step 4  Campaign bonus             Bonus = campaign points, up to the cap per cardholder per year
Step 5  Standalone selling price   SSP per point = RV × (1 − B)
Step 6  Rewards liability          Liability = Outstanding points × SSP per point
Step 7  Deferred revenue at issue  Deferred = Points issued × SSP per point
Step 8  Revenue on redemption      Revenue = Points redeemed × RV
Step 9  Breakage true-up           Change in liability = Outstanding points × RV × (B_old − B_new)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Eligible spend | Purchases excluding cash advances, balance transfers, fees and interest | CAD | Cardinal |
| earn rate | Points or cash back earned per dollar, by category and card | decimal | Rewards Ledger |
| RV | Redemption value of a point | CAD | Rewards Ledger |
| B | Breakage rate, the share of points expected never to be redeemed | percent | Finance |
| SSP | Standalone selling price, the value allocated to a point at issue | CAD | calculated |
| Outstanding points | Points earned less points redeemed, expired or reversed | points | Rewards Ledger |

## Conventions

- **Eligibility.** Points are not earned on cash advances, balance transfers, fees or interest.
- **Posting.** Points post when the purchase posts. Whole points only; a part point is rounded down on each transaction.
- **Returns.** Points and cash back earned on an item are taken back when it is returned. If the points have already been redeemed, the balance goes negative and is cleared by later earnings.
- **Cash back.** Cash back accrues daily in the Rewards Ledger and is posted to the account monthly. A quarterly cap on a bonus category is tracked per calendar quarter.
- **Campaigns.** A campaign bonus is not stackable with another campaign and is subject to the annual cap. A welcome bonus is clawed back if the account is closed within the clawback period.
- **IFRS 15.** The bank treats points as a separate performance obligation. Part of the interchange revenue is deferred at the standalone selling price and recognised as points are redeemed.
- **Breakage.** Breakage is estimated from the redemption curve of past cohorts, reviewed each quarter and trued up through the income statement.
- **Currency and timing.** All amounts are in Canadian dollars. The liability is measured at month end after the final posting run.

## Worked example

Illustrative values, not current parameters. A card earns 4 points for each dollar on travel, 2.5 on dining and 1 on everything else. In a month a cardholder spends 1,200 dollars on travel, 300 on dining and 2,000 elsewhere, and returns a 200 dollar item bought in the other category.

1. Points: 1,200 × 4 + 300 × 2.5 + 2,000 × 1 = 7,550.
2. Return of 200: 200 × 1 = 200 points reversed. Net points = 7,350.
3. With a redemption value of 1.10 cents and breakage of 12%, SSP per point = 1.10 × (1 − 0.12) = 0.968 cents. Deferred revenue on 7,350 points = 71.15 dollars.
4. If the same 7,350 points are later redeemed at 1.10 cents each, revenue recognised = 80.85 dollars.

A programme with 18,000,000 points outstanding has a liability of 18,000,000 × 0.968 cents = 174,240 dollars. If breakage is re-estimated from 12% to 10%, the liability rises by 18,000,000 × 1.10 cents × 2% = 3,960 dollars.

For cash back, a card with a base rate of 0.5% and a bonus rate of 2% on up to 5,000 dollars of groceries a quarter has quarterly spend of 7,000 on groceries and 3,000 elsewhere. Cash back = 5,000 × 2% + 2,000 × 0.5% + 3,000 × 0.5% = 125.00.

## Parameters

The calibrated parameters are named here and valued in the *Card Rewards Points Accrual and Liability: Parameter Schedule*:

- earn rates by card and category;
- the quarterly cap on the bonus category;
- the annual campaign bonus cap per cardholder;
- redemption value and breakage rate;
- the resulting liability per point.

## Controls and governance

The Head of Card Services owns the earning rules; the Controller owns the liability measurement under the *Accounting Policy Manual*. The Rewards Ledger and Cardinal are reconciled daily on points issued, and Finance reconciles the liability to the general ledger monthly. The breakage estimate is approved quarterly by the Chief Financial Officer's delegate and validated by the Internal Audit function each year. Manual point adjustments follow *Rewards Points Adjustments and Redemption Exceptions* with a second approver above a set size, and every adjustment is reported to the Head of Card Services monthly.

## Regulatory basis

IFRS 15, applied under the *Accounting Policy Manual*, governs when revenue allocated to points is recognised. The *Financial Consumer Protection Framework Regulations* and the *Bank Act* require that rewards terms and changes to them are disclosed clearly. The Competition Bureau's rules on representations apply to how rewards are advertised.

## Related documents

*Rewards Points Adjustments and Redemption Exceptions*, *Travel Rewards Card: Staff Operating Guide*, *Cash Back Card: Staff Operating Guide*, *Credit card (all personal cards): Staff Operating Guide*.
