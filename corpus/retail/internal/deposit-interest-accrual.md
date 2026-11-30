---
title: "Deposit Interest Accrual: Tiered and Blended Rates"
id: deposit-interest-accrual
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Everyday Banking and Deposits"
version: "2.3"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay accrues daily interest on savings and chequing balances, with tiered and blended rate structures and promotional bonuses, and how it calculates GIC interest and early redemption."
systems: [tidewater]
products: [everyday-savings, high-interest-savings, gic]
refers_to: [deposit-interest-accrual-parameters, everyday-savings-pricing-and-parameters, gic-pricing-and-parameters]
related: [sop-deposit-rate-change, sop-gic-maturity-and-redemption, everyday-savings-operating-guide, high-interest-savings-operating-guide, gic-operating-guide]
---

# Deposit Interest Accrual: Tiered and Blended Rates

## Purpose and scope

This methodology explains how Tidewater accrues and posts interest on personal savings and interest-bearing chequing accounts, how tiered and blended rate structures differ, how promotional bonus interest is calculated and how interest on Guaranteed Investment Certificates (GICs) is calculated, including early redemption. It applies to Everyday Savings, High Interest Savings, interest-bearing chequing and GICs in registered and non-registered plans. Deposits staff, Finance, the disclosure team and the rate change team rely on it.

## Formula

```text
Step 1  Daily interest, flat rate        I_d = ClosingBalance_d × rate / 365
Step 2  Daily interest, blended tiers    I_d = sum over tiers of ( max(min(B, upper_k) − lower_k, 0) × rate_k ) / 365
Step 3  Daily interest, whole-balance    I_d = B × rate_tier(B) / 365
Step 4  Monthly interest                 Interest = sum of I_d for the month, posted on the last business day
Step 5  Promotional bonus                Bonus = eligible new money × bonus rate × days / 365
Step 6  GIC simple interest              I = P × r × days / 365
Step 7  GIC compound interest            M = P × (1 + r / k)^(k × t)
Step 8  Redeemable GIC, early cash       I = P × (r × factor) × days_held / 365
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| B | Closing ledger balance for the day | CAD | Tidewater |
| rate, rate_k | Annual rate for the account or tier | decimal | Tidewater rate table |
| lower_k, upper_k | Tier boundaries | CAD | Tidewater rate table |
| P | GIC principal | CAD | Tidewater |
| r | GIC stated annual rate | decimal | Tidewater |
| k | Compounding periods a year, usually 1 | count | Tidewater |
| factor | Share of the stated rate paid on early redemption | decimal | parameter |

## Conventions

- **Day count.** Actual days over 365, including in leap years, for savings and GICs alike. Each day's interest is carried to six decimals.
- **Blended tiers.** Each slice of the balance earns the rate of its own tier (Step 2). The product disclosure states which products use blended tiers.
- **Whole-balance tiers.** Under Step 3 the entire balance earns the rate of the tier in which it falls. A balance that moves across a boundary changes rate for the whole balance on that day. No current personal product uses this method; it is retained for legacy balances.
- **Closing balance.** Interest is calculated on the closing ledger balance each day, including weekends and holidays.
- **Posting and rounding.** Interest is posted monthly on the last business day, rounded to the cent, half up. Tax slips use the amounts posted.
- **Bonus interest.** Eligible new money is the part of the balance above the client's average balance in the period before the promotion started. The bonus runs for a fixed number of days and ends automatically.
- **GIC interest.** Simple interest pays annually or at maturity. Compound interest accrues at the compounding frequency and pays at maturity, with part years counted by actual days.
- **Redeemable GICs.** Interest is not paid on a GIC cashed in the initial lock-in period. After it, interest on the cashed amount is paid at a reduced share of the stated rate for the days held.
- **Non-redeemable GICs.** These are redeemed only in the cases the product allows, and interest is adjusted for any funding break cost to Treasury.

## Worked example

Illustrative values, not current parameters. A savings product has blended tiers: the first 5,000 dollars earns 0.15%, the next 20,000 earns 0.40% and anything above 25,000 earns 0.80%.

1. A balance of 32,000 dollars: daily interest = (5,000 × 0.15% + 20,000 × 0.40% + 7,000 × 0.80%) / 365 = 0.393151.
2. Interest for a 31-day month = 12.19, a blended rate of 0.4484%.
3. Under the whole-balance method the entire 32,000 would earn 0.80%, or 21.74 for the month.

A promotion pays a bonus of 0.60% for 90 days on 8,000 dollars of eligible new money: 8,000 × 0.60% × 90 / 365 = 11.84.

For GICs, 20,000 dollars at a stated rate of 3.20% for 180 days earns simple interest of 20,000 × 3.20% × 180 / 365 = 315.62. A compound GIC of 10,000 at 3.40% for three years matures at 10,000 × 1.034^3 = 11,055.07, interest of 1,055.07. If the 20,000 dollar GIC were redeemable and cashed after 200 days at an early-redemption factor of 50%, interest is 20,000 × 3.20% × 50% × 200 / 365 = 175.34.

## Parameters

The calibrated parameters are named here and valued in the *Deposit Interest Accrual: Tiered and Blended Rates: Parameter Schedule*:

- tier boundaries and the approved rate corridor by tier;
- rates in force for each savings product;
- bonus rate rules, including the new-money test;
- early-redemption factors for redeemable and non-redeemable GICs.

## Controls and governance

The Head of Everyday Banking and Deposits owns the method, and the Retail Pricing Committee approves corridors and promotions. A rate change goes through *Deposit Rate Change Implementation*: it is loaded into Tidewater by one analyst and verified by a second, then tested before the first posting under new rates. Finance reconciles interest expense to Tidewater monthly, and Treasury receives the accrual for the interest rate risk measures. Each quarter, deposit operations recalculates 100 accounts across the product range, including tier boundary cases and leap-year days. Customer-facing rates must match the rate table to the basis point.

## Regulatory basis

The *Financial Consumer Protection Framework Regulations* require deposit account disclosures to describe how interest is calculated and paid, and the *Bank Act* requires notice of changes to the terms. The *Income Tax Act* requires information returns for interest, and the *Canada Deposit Insurance Corporation Act* sets the coverage that the disclosures must describe.

## Related documents

*Deposit Rate Change Implementation*, *GIC Maturity, Renewal and Early Redemption*, *Everyday Savings: Staff Operating Guide*, *Guaranteed Investment Certificates: Staff Operating Guide*.
