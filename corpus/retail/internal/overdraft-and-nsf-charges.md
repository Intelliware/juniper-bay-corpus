---
title: "Overdraft Interest and NSF Charges"
id: overdraft-and-nsf-charges
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Everyday Banking and Deposits"
version: "1.4"
effective: 2026-03-12
review: 2027-03-12
summary: "How Juniper Bay accrues overdraft interest and the protection fee, decides whether to pay or return an item, and applies the non-sufficient-funds charge rules in force since March 2026."
systems: [tidewater, keelson]
products: [overdraft-protection, everyday-chequing]
policies: [fair-treatment]
refers_to: [overdraft-and-nsf-charges-parameters, overdraft-protection-pricing-and-parameters]
related: [sop-nsf-and-overdraft-charges, overdraft-protection-operating-guide, personal-fee-guide, everyday-chequing-operating-guide, hardship-programme-operating-guide]
---

# Overdraft Interest and NSF Charges

## Purpose and scope

This methodology explains how Keelson and Tidewater calculate interest on an overdraft, apply the Overdraft Protection fee, decide whether to pay or return an item that exceeds the available balance, and charge for a non-sufficient-funds (NSF) item. It applies to personal chequing accounts with or without Overdraft Protection. Deposits staff, branch and contact centre staff, Collections and the disclosure team rely on it. It reflects the federal limits on NSF charges that came into force on 12 March 2026.

## Formula

```text
Step 1  Available balance         Avail = LedgerBalance − Holds + OverdraftLimit
Step 2  Pay/no-pay test           Pay the item if Avail + Cushion ≥ ItemAmount, subject to the item size cap
Step 3  Overdraft interest        I_d = OverdraftBalance_EOD × rate / 365; charged monthly
Step 4  Protection fee            Fee = monthly fee in any month in which the overdraft is used
Step 5  NSF shortfall             Shortfall = ItemAmount − Avail
Step 6  NSF charge                Charge = NSF fee if all of the following hold:
                                    - the item is returned unpaid
                                    - Shortfall ≥ 10
                                    - no NSF charge on the account in the previous two business days
                                  otherwise Charge = 0
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| LedgerBalance | Account balance after posted items | CAD | Tidewater |
| Holds | Funds on hold, including uncleared deposits | CAD | Tidewater |
| OverdraftLimit | Approved overdraft limit, zero without protection | CAD | Keelson |
| Cushion | Discretionary allowance above the limit | CAD | parameter |
| ItemAmount | Cheque, pre-authorized debit or other item presented | CAD | Tidewater |
| rate | Overdraft annual interest rate | decimal | Keelson |
| NSF fee | Charge for a returned item | CAD | parameter |

## Conventions

- **Day count.** Actual days over 365. Interest is calculated on the end-of-day overdrawn balance, charged monthly and added to the overdraft balance.
- **Limit.** The limit is set by Pilot under *Overdraft Protection: Pricing and Risk Parameters*; this methodology only applies it.
- **Pay or return.** Where Step 2 allows, an item that takes the account above its limit is paid, and a charge for an item paid beyond the limit may apply as set out in the product terms. Where it does not, the item is returned.
- **NSF cap.** The NSF charge is capped at a fixed maximum per item, may be applied at most once in any two business days on the same account, and may not be applied where the shortfall is under the de minimis amount. A returned item that is later re-presented is a new item for the two-business-day rule only if the charge window has passed.
- **Business days.** Weekends and statutory holidays are not business days. The two-day window runs from the business day of the previous charge.
- **Charges are not interest.** The NSF charge and the protection fee are not interest and are not included in the overdraft interest calculation.
- **Express consent.** An overdraft is only available to a client who has expressly consented to the product. Items on an account without it are returned, not paid.
- **Reversals.** Reversals follow the *Retail Pricing Exception Authorities*. Repeated reversals prompt a hardship conversation.
- **Rounding.** Interest is rounded to the cent, half up.

## Worked example

Illustrative values, not current parameters. An account has an overdraft rate of 18.40%. In a 30-day month the account is overdrawn by 150 dollars at the end of each of 10 days and by 420 dollars at the end of each of 6 days.

1. Dollar-days = 150 × 10 + 420 × 6 = 4,020.
2. Interest = 4,020 × 18.40% / 365 = 2.03.
3. The overdraft was used, so the monthly protection fee applies as well.

NSF example on an account with no overdraft limit. Item A of 85 dollars is presented when the available balance is 40.

4. Shortfall = 85 − 40 = 45, above the de minimis amount. Item A is returned and the NSF fee is charged.
5. Item B of 60 is presented the next business day and also returned. It is within two business days of the last charge, so no fee is charged.
6. Three business days later item C of 30 is presented with an available balance of 22. The shortfall is 8, below the de minimis amount, so no fee is charged.

Pay/no-pay example: an account has a ledger balance of 100, an overdraft limit of 300 and a discretionary cushion of 50. Available balance is 400. An item of 440 is paid, because 400 + 50 = 450 is at least 440. An item of 460 is returned.

## Parameters

The calibrated parameters are named here and valued in the *Overdraft Interest and NSF Charges: Parameter Schedule*:

- overdraft annual interest rate;
- discretionary cushion by behaviour score band;
- maximum item size for discretionary payment;
- the protection fee and the NSF charge level.

The overdraft limits and decision cut-offs are in *Overdraft Protection: Pricing and Risk Parameters*.

## Controls and governance

The Head of Everyday Banking and Deposits owns the method and the Chief Retail Credit Officer approves changes to the cushion. Keelson and Tidewater share the same available-balance logic, tested at each release against a pack of 80 item sequences covering the two-business-day rule and the shortfall test. A charge applied outside the rules is a compliance incident and the client is refunded within five business days. Each month, deposit operations recalculates overdraft interest on a sample of 100 accounts and reports NSF charges by branch to Retail Compliance. Fair treatment rules apply to clients in repeated overdraft.

## Regulatory basis

The *Financial Consumer Protection Framework Regulations*, as amended in 2026, limit the NSF charge to 10 dollars, allow at most one charge in two business days and bar a charge where the account is short by less than 10 dollars. The *Bank Act* and the same regulations require express consent to an overdraft, an information box describing the cost, and notice of changes to fees. The *Criminal Code* caps the criminal interest rate at 35% annual percentage rate.

## Related documents

*NSF and Overdraft Charge Application*, *Overdraft Protection: Staff Operating Guide*, *Personal Banking Fee Guide*, *Financial Hardship Programme: Staff Operating Guide*.
