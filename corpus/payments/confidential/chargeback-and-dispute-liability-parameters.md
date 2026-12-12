---
title: "Card Dispute and Chargeback Liability: Parameter Schedule"
id: chargeback-and-dispute-liability-parameters
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Card Issuing Processing"
version: "2.2"
effective: 2026-04-15
review: 2027-04-15
summary: "Current provisional credit thresholds, evidence review time, the minimum chargeback amount, write-off authority by role and the recovery-rate trigger for card disputes."
systems: [cardinal, switchyard]
policies: [fraud-mgmt-policy]
refers_to: [chargeback-and-dispute-liability, fraud-mgmt-policy-limits-schedule]
related: [chargeback-and-dispute-liability, fraud-mgmt-policy-limits-schedule, sop-card-dispute-chargeback, credit-card-pricing-and-parameters]
supersedes: [chargeback-and-dispute-liability-parameters-v1]
---

# Card Dispute and Chargeback Liability: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values named in *Card Dispute and Chargeback Liability*. It is confidential to Juniper Bay Payments and is configured in Cardinal. Reimbursement and goodwill authority for Fraud Operations is held in the *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*, and goodwill refund limits for retail staff are held in the retail pricing exception authorities. This schedule covers only the dispute and chargeback workflow.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Intake credit threshold, fraud-coded dispute | CAD 2,350 | 2026-04-15 | CAD 1,800 | Payments Risk Committee | Most fraud losses are small and fast credit supports client trust |
| Intake credit threshold, other dispute | CAD 465 | 2026-04-15 | CAD 400 | Payments Risk Committee | Balances client experience against the cost of reversing credits |
| Evidence review time before credit above threshold | 4 business days | 2026-04-15 | 5 business days | Head of Card Issuing Processing | Fits the public commitment to resolve most disputes in 30 days |
| Minimum amount for a chargeback filing | CAD 12.75 | 2026-04-15 | CAD 15.00 | Head of Card Issuing Processing | Below this the network fee and handling cost exceed recovery |
| Write-off authority, dispute analyst | CAD 385 per case | 2026-04-15 | CAD 300 | Payments Risk Committee | Unrecoverable amounts after a closed chargeback |
| Write-off authority, team lead | CAD 2,150 per case | 2026-04-15 | CAD 1,750 | Payments Risk Committee | |
| Write-off authority, Head of Card Issuing Processing | CAD 19,250 per case | 2026-04-15 | CAD 15,000 | Payments Risk Committee | |
| Write-off authority above the Head of Card Issuing Processing | Chief Risk Officer | 2026-04-15 | Chief Risk Officer | Payments Risk Committee | Unchanged |
| Recovery-rate review trigger | Quarterly recovery rate below 61.5% | 2026-04-15 | 58.0% | Payments Risk Committee | Triggers a root-cause review of lost representments |

The public commitments are unchanged: clients should raise a dispute within 60 days of the statement date, no fee is charged to investigate, most disputes resolve within 30 days and all within 90, and a provisional credit is reversed with at least 5 business days' notice.

## Review triggers

Card Issuing Processing reviews the schedule each year and sooner when:

- The quarterly recovery rate falls below the trigger, or write-offs exceed 0.9% of disputed value in a quarter.
- The card networks change a filing deadline or fee that affects the minimum filing amount.
- A fraud scam pattern changes the mix of dispute reason codes by more than 10 percentage points.
- A change to the zero-liability promise or the Financial Consumer Protection Framework alters the credit rules.

## Worked example with current values

A client disputes a CAD 842.60 card-not-present purchase for goods that were never delivered, coded as non-delivery rather than fraud.

1. The amount is above the CAD 465 intake threshold, so credit waits for evidence review, which must finish within 4 business days.
2. The review supports the claim, the credit is posted, and the chargeback is filed because CAD 842.60 is well above the CAD 12.75 minimum.
3. On a separate case, the merchant defends and wins a CAD 1,250.00 chargeback. The credited CAD 1,250.00 is not recovered, so the write-off is CAD 1,250.00. That is above the analyst's CAD 385 but within the team lead's CAD 2,150, so a team lead approves it.

A fraud-coded dispute of CAD 1,980.00 is below the CAD 2,350 fraud threshold and is credited at intake on the day it is received.
