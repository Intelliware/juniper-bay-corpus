---
title: "Credit Card Interest and Grace Period"
id: card-interest-and-grace-period
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Card Services"
version: "2.2"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay calculates daily credit card interest on purchases, cash advances and balance transfers, and how the interest-free grace period is granted and lost."
systems: [cardinal]
policies: [retail-credit-policy]
products: [credit-card]
refers_to: [card-interest-and-grace-period-parameters, credit-card-pricing-and-parameters]
related: [sop-card-statement-and-interest-review, sop-card-interest-reversal, credit-card-operating-guide, card-minimum-payment-and-allocation, retail-card-services-procedure]
---

# Credit Card Interest and Grace Period

## Purpose and scope

This methodology explains how Cardinal calculates interest on personal credit card accounts: purchases, cash advances and balance transfers, including promotional rates, and how the interest-free grace period works. It applies to the Cash Back Card, Travel Rewards Card, Low Rate Card and Secured Card. Card Services, the contact centre, the disclosure team and the statement review team rely on it, and the same logic supports interest reversal decisions.

## Formula

```text
Step 1  Daily periodic rate        DPR_type = APR_type / 365
Step 2  Daily interest             I_d = DailyBalance_type × DPR_type
Step 3  Purchases, grace kept      Interest on purchases = 0 when the previous statement balance was paid in full by the due date
Step 4  Purchases, grace lost      Interest = sum of I_d from each purchase's transaction date until paid
Step 5  Cash advances              Interest = sum of I_d from the transaction date until paid, with no grace
Step 6  Balance transfers          Interest = sum of I_d at the transfer rate from the posting date until paid
Step 7  Interest charged           Interest is charged on the statement date and added to the balance
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| APR_type | Annual interest rate for the balance type | decimal | Cardinal rate table by card |
| DPR_type | Daily periodic rate | decimal | calculated |
| DailyBalance_type | End-of-day balance of the type, after payments | CAD | Cardinal |
| Statement balance | New balance on the statement | CAD | Cardinal |
| Due date | Last day to pay without losing the grace period | date | Cardinal |

## Conventions

- **Day count.** The year is 365 days, including in leap years, and the disclosed daily rate is the annual rate divided by 365.
- **No daily compounding.** Interest is added to the balance on the statement date and bears interest from then on, so it compounds monthly.
- **Grace period.** The cardholder pays no interest on purchases shown on a statement if the whole statement balance is paid by the due date. The due date is never fewer than 21 days after the statement date. A partial payment loses the grace period for those purchases.
- **Loss of grace.** When grace is lost, interest runs on each purchase from its transaction date, not the statement date. It continues on the reduced balance after any payment.
- **Regaining grace.** The grace period returns on the cycle after the cardholder pays the full statement balance by the due date. Interest on balances carried from earlier cycles is charged on the next statement.
- **Cash and transfers.** There is no grace for cash advances. Balance transfers use the transfer rate and fee in the offer; a promotional rate ends on its stated date and the balance moves to the purchase rate.
- **Payment application.** Payments go first to interest and fees, then to balances as set out in *Credit Card Minimum Payment and Payment Allocation*.
- **Rounding.** Daily amounts are carried to six decimals; the charge is rounded to the cent, half up.

## Worked example

Illustrative values, not current parameters. A card has a purchase rate of 19.50% and a cash advance rate of 22.50%. The October statement, dated 31 October, shows purchases of 300 dollars made on 4 October, 500 on 12 October and 400 on 20 October, a balance of 1,200. The cardholder pays 400 on the November due date, 25 November, instead of the full balance. In November there are no new purchases. A cash advance of 500 dollars is taken on 10 November.

1. Daily purchase rate = 19.50% / 365 = 0.0534247%.
2. Interest in the October cycle, because grace is lost: 300 × DPR × 27 days + 500 × DPR × 19 + 400 × DPR × 11 = 11.75.
3. Interest in November: 1,200 for 24 days and 800 for 6 days, after the payment on 25 November: 1,200 × DPR × 24 + 800 × DPR × 6 = 17.95.
4. Purchase interest on the November statement = 11.75 + 17.95 = 29.70.
5. Cash advance interest from 10 to 30 November, 21 days at 22.50%: 500 × 22.50% / 365 × 21 = 6.47.

Had the cardholder paid the full 1,200 by 25 November, the purchase interest would be zero, but the cash advance interest would still be 6.47 because cash has no grace.

## Parameters

The calibrated parameters are named here and valued in the *Credit Card Interest and Grace Period: Parameter Schedule*:

- purchase and cash advance rates by card;
- promotional balance transfer rate, period and fee;
- days from statement to due date;
- the rate increase after missed payments and the conditions for its removal.

## Controls and governance

The Head of Card Services owns the method; the Retail Pricing Committee approves rate changes and the Chief Retail Credit Officer approves the penalty rate rules. Cardinal's interest engine is tested each release against a reference pack of statements. Each month Card Services recalculates interest on a sample of 200 statements, including accounts that lost and regained grace, and reports differences to Finance. Interest reversals follow *Interest and Fee Reversal Requests*. Rate increases need advance notice and, where the framework requires, consent, and the disclosure team keeps the information box in line with the schedule.

## Regulatory basis

The *Bank Act* and the *Financial Consumer Protection Framework Regulations* require the information box to show rates, the grace period and how interest is calculated, and require the minimum payment due date to be at least 21 days after the statement cycle ends. The same rules govern the annual percentage rate and the cost of borrowing. The *Criminal Code* sets a criminal interest rate, 35% annual percentage rate from 2025, which no rate in the bank's rate table may exceed.

## Related documents

*Card Statement Cycle and Interest Charge Review*, *Interest and Fee Reversal Requests*, *Credit card (all personal cards): Staff Operating Guide*, *Credit Card Minimum Payment and Payment Allocation*.
