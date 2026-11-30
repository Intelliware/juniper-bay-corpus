---
title: "Retail Application Scorecard and Credit Limit Assignment: Parameter Schedule"
id: retail-application-scorecard-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Retail Credit Risk Strategy"
version: "3.1"
effective: 2026-09-01
review: 2027-03-01
summary: "Current score scale, approve and decline cut-offs by product, credit card limit matrix and override tolerances for the retail application scorecard."
systems: [pilot, bureau-gateway]
refers_to: [retail-application-scorecard, retail-credit-policy-limits-schedule]
related: [credit-card-pricing-and-parameters, personal-loan-pricing-and-parameters, retail-credit-policy-limits-schedule, sop-card-application-decisioning]
---

# Retail Application Scorecard and Credit Limit Assignment: Parameter Schedule

This schedule holds the current calibrated values for the *Retail Application Scorecard and Credit Limit Assignment* methodology. The bureau score auto-decline cut-offs, the maximum debt service ratios and the total unsecured exposure caps are set in the *Retail Credit Policy: Limits and Delegated Authorities Schedule* and the product pricing and risk documents, and apply in addition to the application score cut-offs below. All figures are fictional and illustrative.

## Scale

| Parameter | Current value | Effective | Previous value | Approving body |
|---|---|---|---|---|
| Target score and odds | 600 points at odds of 50 to 1 | 2026-03-02 | 600 at 40 to 1 | Credit Risk Committee |
| Points to double the odds | 20 | 2026-03-02 | 25 | Credit Risk Committee |

The scale was changed when the scorecards were redeveloped in 2026, so that 624 points means odds of about 115 to 1 and a probability of default of 0.86%.

## Cut-offs by product

| Product | Approve at or above | Refer | Decline below | Effective | Previous approve cut-off |
|---|---|---|---|---|---|
| Credit card | 624 | 598 to 623 | 598 | 2026-09-01 | 628 |
| Personal loan | 632 | 606 to 631 | 606 | 2026-09-01 | 634 |
| Personal line of credit | 640 | 612 to 639 | 612 | 2026-09-01 | 642 |
| Overdraft limit | 612 | 590 to 611 | 590 | 2026-09-01 | 616 |

Approval needs the score cut-off, the bureau cut-off and the debt service test; the strictest of the three decides.

## Credit card limit matrix

| Score band | Cap | Previous cap |
|---|---|---|
| 624 to 649 | CAD 3,500 | CAD 3,000 |
| 650 to 679 | CAD 7,500 | CAD 7,000 |
| 680 to 709 | CAD 12,250 | CAD 11,500 |
| 710 and above | CAD 18,250 | CAD 17,500 |

The income multiplier is 21.5% of gross annual income. The limit is the lowest of the band cap, the income multiplier and the debt service headroom, which uses the card payment factor of 3% of the limit and the maximum TDS of 42% in *Credit card (all personal cards): Pricing and Risk Parameters*, rounded down to the nearest 50 dollars. The total of all cards is limited by the unsecured exposure cap in that document.

## Override tolerances

| Measure | Tolerance | Previous | Approving body |
|---|---|---|---|
| Low-side override rate | 3.6% of applicants below the approve cut-off | 4.5% | Credit Risk Committee |
| High-side override rate | 7.2% of applicants above the approve cut-off | 8.0% | Credit Risk Committee |

## Review triggers

The Head of Retail Credit Risk Strategy reviews the schedule when:

- the population stability index of any scorecard exceeds 0.18;
- the Gini coefficient of a scorecard falls by more than 0.04 from development;
- actual default rates in a score band differ from the predicted rate by more than 25%;
- an override rate is outside tolerance for two months running.

## Worked example with current values

A card applicant scores 668 and has gross income of 78,000 dollars, monthly housing and debt payments of 1,350 and a clean policy check.

1. 668 is at or above the card approve cut-off of 624, so the decision is Approve. The odds are 50 × 2^(68/20) = 528 to 1.
2. Band cap for 650 to 679: 7,500.
3. Income multiplier: 21.5% × 78,000 = 16,770.
4. Debt service headroom: (42% × 6,500 − 1,350) / 3% = 46,000.
5. The limit is the lowest, 7,500.

A second applicant scores 712, earns 52,000 and has payments of 1,100. The band cap is 18,250, the income multiplier gives 11,180 and the headroom gives 24,000, so the limit is 11,180, which rounds down to 11,150. A card applicant who scores 610 is in the refer band, 598 to 623, and goes to Retail Credit Underwriting.

For overrides, if 150 of 4,200 applicants below the cut-off are approved the low-side rate is 3.57%, inside the tolerance. If 760 of 9,800 applicants above it are declined, the high-side rate is 7.76%, above the 7.2% tolerance.
