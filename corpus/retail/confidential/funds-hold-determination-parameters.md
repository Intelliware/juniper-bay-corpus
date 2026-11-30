---
title: "Cheque Funds Hold Determination: Parameter Schedule"
id: funds-hold-determination-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Everyday Banking and Deposits"
version: "1.8"
effective: 2026-09-01
review: 2027-03-01
summary: "Current risk score bands, shorter internal hold durations, immediate release amount and new-account rule for cheque deposits."
systems: [tidewater, image-clearing, teller-one]
refers_to: [funds-hold-determination]
related: [sop-cheque-deposit-holds, everyday-chequing-pricing-and-parameters, overdraft-and-nsf-charges-parameters, retail-everyday-banking-and-deposits-overview]
---

# Cheque Funds Hold Determination: Parameter Schedule

This schedule holds the current calibrated values for the *Cheque Funds Hold Determination* methodology. The statutory maximum holds and exceptions are public and are held in the Tidewater regulation table; this schedule sets only Juniper Bay's own risk-based choices, which are never longer than the maximum except under an exception. All figures are fictional and illustrative.

## Risk bands

| Band | Cheque risk score | Treatment |
|---|---|---|
| Low | below 30 | Shorter internal hold and higher immediate release |
| Medium | 30 to 64 | Statutory maximum hold and statutory immediate access |
| High | 65 or more | Statutory maximum hold and review of the deposit before release |
| Suspect | 88 or more | Hold under the exception for reasonable grounds to suspect fraud, with a hold notice and manual review |

The Suspect band is a subset of the High band; a score of 88 or more is treated as Suspect.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Low band hold, cheque of 1,500 dollars or less | 2 business days in person, 3 business days other channels | 2026-03-02 | 3 and 4 | Chief Retail Credit Officer | Fraud losses on low-score deposits were below plan |
| Low band hold, cheque over 1,500 dollars | 4 business days in person, 5 business days other channels | 2026-03-02 | 5 and 6 | Chief Retail Credit Officer | Same |
| Low band immediate release | first CAD 750 of the cheque | 2026-03-02 | CAD 500 | Chief Retail Credit Officer | Competitive offer for established clients |
| New-account amount threshold | cheques over CAD 1,300 on an account under 90 days old | 2026-03-02 | CAD 1,100 | Head of Everyday Banking and Deposits | Fraud in new accounts is concentrated in larger cheques |
| New-account hold | 10 business days | 2026-03-02 | 8 business days | Head of Everyday Banking and Deposits | Time for the paying institution to return a fraudulent item |

The thresholds are reviewed by the model owner each year and by the Chief Retail Credit Officer when the model is recalibrated.

## Review triggers

The Head of Everyday Banking and Deposits reviews the schedule when:

- deposit fraud losses in the low band exceed 0.015% of low-band deposit value in a quarter;
- the share of deposits in the high or suspect band moves by more than 3 percentage points from the previous quarter;
- the federal government brings new access-to-funds rules into force;
- complaints about holds in a quarter exceed 150.

## Worked example with current values

A client deposits a 2,300 dollar cheque through mobile deposit on Tuesday 6 October 2026, with a cheque risk score below 30.

1. Low band, cheque over 1,500, other channel: 5 business days.
2. Immediate release: the first 750 dollars on the next business day, Wednesday 7 October.
3. Counting from 6 October with Thanksgiving Monday 12 October excluded: Wed 7 (1), Thu 8 (2), Fri 9 (3), Tue 13 (4), Wed 14 (5).
4. The remaining 1,550 dollars is released on Wednesday 14 October. At a medium score the same cheque would release 100 dollars on 7 October and 2,200 on Monday 19 October.

A client whose account is 60 days old deposits a 1,900 dollar cheque. It is over the 1,300 threshold on an account under 90 days old, so the new-account hold of 10 business days applies from Tuesday 6 October, and the release is Wednesday 21 October.
