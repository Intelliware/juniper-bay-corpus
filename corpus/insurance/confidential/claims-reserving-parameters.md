---
title: "Claims Reserving and Incurred But Not Reported: Parameter Schedule"
id: claims-reserving-parameters
division: insurance
classification: confidential:insurance
doc_type: parameter-schedule
owner: "Head of Actuarial and Appointed Actuary"
version: "2.7"
effective: 2026-03-02
review: 2026-09-02
summary: "Current tail factors, expected loss ratios by line, handling expense rate and method-switch threshold used in claims reserving."
systems: [claimsdesk, actuarial-engine]
refers_to: [claims-reserving]
related: [insurance-risk-committee-minutes-2026-09, travel-medical-pricing-and-parameters, health-dental-pricing-and-parameters, insurance-quarterly-review-fy2026-q3]
---

# Claims Reserving and Incurred But Not Reported: Parameter Schedule

## Purpose and status

This schedule holds the calibrated parameters for *Claims Reserving and Incurred But Not Reported*. It is confidential to Insurance because it determines the size of the claims liability. Two expected loss ratios are the pricing bases already set in the product parameters: the Travel Medical Insurance pricing basis of 68.5% and the Health and Dental Insurance target annual loss ratio of 78.5%. Soundings carries copies, and the reserving actuary confirms the match after each change. Changes take effect from the next quarter-end valuation.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Tail factor, Travel Medical Insurance | 1.004 | 2026-03-02 | 1.006 | Appointed Actuary | Late-reported travel claims are small |
| Tail factor, Health and Dental Insurance | 1.012 | 2026-03-02 | 1.012 | Appointed Actuary | Unchanged |
| Tail factor, Mortgage Protection Insurance | 1.038 | 2026-03-02 | 1.035 | Appointed Actuary | Disability claims reopen |
| Tail factor, Loan and Line Protection | 1.029 | 2026-03-02 | 1.027 | Appointed Actuary | Job loss and disability payments extend |
| Tail factor, Card Balance Protection | 1.009 | 2026-03-02 | 1.010 | Appointed Actuary | Short payout |
| Tail factor, Term Life Insurance | 1.021 | 2026-03-02 | 1.020 | Appointed Actuary | Delayed death claim reporting |
| Expected loss ratio, Travel Medical Insurance | 68.5% | 2025-09-01 | 66.0% | Appointed Actuary | Pricing basis |
| Expected loss ratio, Health and Dental Insurance | 78.5% | 2025-09-01 | 77.0% | Appointed Actuary | Product target |
| Expected loss ratio, Card Balance Protection | 56.5% | 2026-03-02 | 55.0% | Appointed Actuary | Mid-point of the pricing band |
| Expected loss ratio, Mortgage Protection Insurance | 41.5% | 2026-03-02 | 43.0% | Appointed Actuary | Recent experience |
| Expected loss ratio, Loan and Line Protection | 47.5% | 2026-03-02 | 46.0% | Appointed Actuary | Job loss incidence higher than priced |
| Expected loss ratio, Term Life Insurance | 62.5% | 2026-03-02 | 61.0% | Appointed Actuary | Reinsurance cost and experience |
| Claims handling expense rate | 3.85% of unpaid claims | 2026-03-02 | 4.2% | Head of Actuarial | Digital claims intake reduces cost per claim |
| Method switch (BF replaces chain-ladder) | less than 72.5% of ultimate paid | 2026-03-02 | less than 70% | Appointed Actuary | Greater caution on immature periods |
| Large-loss threshold, travel medical and health and dental | CAD 142,500 per claim | 2026-03-02 | CAD 125,000 | Appointed Actuary | Fewer claims need separate treatment |

## Review triggers

Reviewed every six months and after each back-test. An earlier review follows adverse development of more than 5% of the opening reserve for any line in two consecutive quarters, a change in the claims process (such as Digital Claims Intake) that changes payment timing, a change in reinsurance, or an observation from the external auditor.

## Worked example with current values

Travel Medical Insurance, valuation at the quarter end. Selected age-to-age factors are 1.7934, 1.2169, 1.0895 and 1.0250, and the tail factor is 1.004. The cumulative factors are 1.0040 (age 5), 1.0291 (age 4), 1.1212 (age 3), 1.3644 (age 2) and 2.4469 (age 1). Amounts are CAD thousands.

- Accident period 4 has paid 2,260 at age 2. It is 1 ÷ 1.3644 = 73.3% developed, which is above the 72.5% switch level, so the chain-ladder applies: ultimate = 2,260 × 1.3644 = 3,084; unpaid = 824.
- Accident period 5 has paid 1,400 at age 1. It is 40.9% developed, below 72.5%, so Bornhuetter-Ferguson applies. With earned premium of 3,100 and an expected loss ratio of 68.5%: ultimate = 1,400 + 0.685 × 3,100 × (1 − 1 ÷ 2.4469) = 2,656; unpaid = 1,256.
- Unpaid claims for the two periods = 2,079. The handling expense provision at 3.85% is 80. The total provision before discounting is 2,159.

## Governance

Changes are proposed by the reserving actuary, reviewed by the Appointed Actuary and approved as shown. The Insurance Risk and Conduct Committee receives the back-test each quarter. Staff must not share these values outside Actuarial, Finance, Claims leadership and the external auditor.
