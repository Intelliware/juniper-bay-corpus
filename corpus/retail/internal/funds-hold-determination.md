---
title: "Cheque Funds Hold Determination"
id: funds-hold-determination
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Everyday Banking and Deposits"
version: "1.8"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay decides how much of a deposited cheque is available at once and when the rest is released, applying the Bank Act access-to-funds limits and its own risk-based shorter holds."
systems: [tidewater, image-clearing, teller-one]
policies: [fair-treatment]
refers_to: [funds-hold-determination-parameters]
related: [sop-cheque-deposit-holds, everyday-chequing-operating-guide, personal-fee-guide, overdraft-and-nsf-charges, retail-everyday-banking-and-deposits-procedure]
---

# Cheque Funds Hold Determination

## Purpose and scope

This methodology explains how Tidewater determines the hold on a cheque deposited to a personal account: the amount available at once, the date the rest is released, and when Juniper Bay releases funds sooner than the legal maximum. It applies to Canadian-dollar cheques drawn on a Canadian financial institution and deposited in a branch through Teller One, at an ATM, by mobile deposit or by mail, with images captured through the Cheque Image Exchange. Branch staff, contact centre staff and deposit operations rely on it, and the clients must be told the hold at the time of deposit.

## Formula

```text
Step 1  Statutory maximum hold     H_max = hold in business days from the regulation table, by cheque amount and channel
Step 2  Immediate access           A_now = min(Cheque, immediate access amount)
Step 3  Cheque risk score          R = score from 0 to 100 from the deposit risk model (higher is riskier)
Step 4  Risk band                  Band = Low, Medium, High or Suspect, by thresholds on R
Step 5  Applied hold               H = H_band (never above H_max) for Low;
                                   H = H_max for Medium and High;
                                   H = new-account hold where the account is under 90 days and the cheque exceeds the new-account amount
Step 6  Release date               Release = deposit business day + H business days
Step 7  Amount released at release  Cheque − A_now
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Cheque | Cheque amount | CAD | Teller One or image capture |
| Channel | In person with an employee, or other (ATM, mobile, mail) | category | Tidewater |
| H_max | Maximum hold in business days under the *Access to Funds Regulations* | days | regulation table in Tidewater |
| R | Cheque risk score | 0 to 100 | Tidewater deposit risk model |
| H_band | Hold for the band | days | parameter |
| Account age | Days since the account was opened | days | Tidewater |

## Conventions

- **Public maximums.** For a cheque of 1,500 dollars or less, the maximum hold is four business days in person and 5 for other channels. For a larger cheque it is 7 and 8. The first 100 dollars is available at once in person and the next business day through other channels.
- **Changes in law.** An amendment to the *Bank Act* in 2026 raises the immediate access amount and removes the in-person and other channel distinction, with regulations to shorten hold days. Tidewater keeps the regulation table with effective dates and applies the version in force on the deposit date.
- **Business days.** Weekends and statutory holidays are not business days. A deposit made after the cut-off or on a non-business day is treated as made on the next business day.
- **Exceptions.** The legal maximums do not bind for a new account under 90 days, a cheque endorsed more than once, a cheque older than six months, a cheque not in Canadian dollars or where there are reasonable grounds to suspect fraud. The reason must be recorded and disclosed in the hold notice.
- **Shorter holds.** Juniper Bay may release funds sooner than the maximum for low-risk deposits. It never holds longer than the maximum except under an exception.
- **Disclosure.** The client receives a hold notice at the time of deposit, on paper, on screen or in the app, with the amount available now, the release date and the reason for any exception.
- **Rounding.** Amounts are in cents; there is no rounding of cheque amounts.

## Worked example

Illustrative values, not current parameters. A client deposits a 2,300 dollar cheque through mobile deposit on Tuesday 6 October 2026. The cheque risk score falls in the medium band.

1. Statutory maximum for an amount over 1,500 through another channel: 8 business days.
2. Immediate access through another channel: 100 dollars on the next business day, Wednesday 7 October.
3. Because the band is medium, the applied hold is the maximum, 8 business days.
4. Counting business days from Tuesday 6 October, Monday 12 October is Thanksgiving and not counted: Wed 7 (1), Thu 8 (2), Fri 9 (3), Tue 13 (4), Wed 14 (5), Thu 15 (6), Fri 16 (7), Mon 19 (8).
5. The remaining 2,200 dollars is released on Monday 19 October.

For a low-risk cheque the band hold might be 3 business days and the amount available at once 300 dollars. A cheque of 900 dollars would then release 300 on the next business day and 600 on the third business day.

## Parameters

The calibrated parameters are named here and valued in the *Cheque Funds Hold Determination: Parameter Schedule*:

- risk score bands and thresholds;
- internal hold durations below the statutory maximum by band;
- immediate release amount for low-risk cheques;
- new-account amount threshold and hold.

## Controls and governance

The Head of Everyday Banking and Deposits owns the method; the Chief Retail Credit Officer approves the risk thresholds and the model owner validates the score under the *Model Risk Management Policy*. Branch staff cannot shorten or lengthen a hold in Teller One without a documented reason and a second approver, and Tidewater logs every override. Each month, deposit operations compares applied holds to the maximum for a sample of 200 deposits, and Retail Compliance reviews the disclosure notices. The share of shortened holds that end in a loss is reported to the Retail Credit Risk Strategy team quarterly. Fair treatment rules apply to clients with a hold they cannot afford.

## Regulatory basis

The *Bank Act* and the *Access to Funds Regulations* set the immediate access amount and the maximum hold for cheques, and the *Cheque Holding Policy Disclosure (Banks) Regulations* require disclosure of the bank's policy. The *Financial Consumer Protection Framework Regulations* require clear information at the time of deposit. Hold periods for 2026 depend on amendments whose in-force date and regulations are still being settled, so the table in Tidewater is the controlling source.

## Related documents

*Cheque Deposits and Funds Holds*, *Everyday Chequing: Staff Operating Guide*, *Personal Banking Fee Guide*, *Overdraft Interest and NSF Charges*.
