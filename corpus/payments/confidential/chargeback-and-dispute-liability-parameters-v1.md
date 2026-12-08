---
title: "Card Dispute and Chargeback Liability: Parameter Schedule (superseded)"
id: chargeback-and-dispute-liability-parameters-v1
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Card Issuing Processing"
version: "2.1"
effective: 2025-10-15
review: 2026-04-15
summary: "Superseded version of the Card Dispute and Chargeback Liability: Parameter Schedule, in force from 2025-10-15 until 2026-04-15."
systems: [cardinal, switchyard]
policies: [fraud-mgmt-policy]
refers_to: [chargeback-and-dispute-liability-parameters, chargeback-and-dispute-liability, fraud-mgmt-policy-limits-schedule]
related: [chargeback-and-dispute-liability-parameters, fraud-mgmt-policy-limits-schedule, sop-card-dispute-chargeback, credit-card-pricing-and-parameters]
superseded_by: chargeback-and-dispute-liability-parameters
---

# Card Dispute and Chargeback Liability: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-10-15 until 2026-04-15. It was replaced by the *Card Dispute and Chargeback Liability: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-04-15. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose and status

This schedule held the calibrated values named in *Card Dispute and Chargeback Liability*. It is confidential to Juniper Bay Payments and is configured in Cardinal. Reimbursement and goodwill authority for Fraud Operations is held in the *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*, and goodwill refund limits for retail staff are held in the retail pricing exception authorities. This schedule covers only the dispute and chargeback workflow.

## Parameter values

| Parameter | Value | Effective | Approving body |
|---|---|---|---|
| Intake credit threshold, fraud-coded dispute | CAD 1,800 | 2025-10-15 | Payments Risk Committee |
| Intake credit threshold, other dispute | CAD 400 | 2025-10-15 | Payments Risk Committee |
| Evidence review time before credit above threshold | 5 business days | 2025-10-15 | Head of Card Issuing Processing |
| Minimum amount for a chargeback filing | CAD 15.00 | 2025-10-15 | Head of Card Issuing Processing |
| Write-off authority, dispute analyst | CAD 300 per case | 2025-10-15 | Payments Risk Committee |
| Write-off authority, team lead | CAD 1,750 per case | 2025-10-15 | Payments Risk Committee |
| Write-off authority, Head of Card Issuing Processing | CAD 15,000 per case | 2025-10-15 | Payments Risk Committee |
| Write-off authority above the Head of Card Issuing Processing | Chief Risk Officer | 2025-10-15 | Payments Risk Committee |
| Recovery-rate review trigger | Quarterly recovery rate below 58.0% | 2025-10-15 | Payments Risk Committee |

The public commitments are unchanged: clients should raise a dispute within 60 days of the statement date, no fee is charged to investigate, most disputes resolve within 30 days and all within 90, and a provisional credit is reversed with at least 5 business days' notice.

## Review triggers

Card Issuing Processing reviews the schedule each year and sooner when:

- The quarterly recovery rate falls below the trigger, or write-offs exceed 0.9% of disputed value in a quarter.
- The card networks change a filing deadline or fee that affects the minimum filing amount.
- A fraud scam pattern changes the mix of dispute reason codes by more than 10 percentage points.
- A change to the zero-liability promise or the Financial Consumer Protection Framework alters the credit rules.
