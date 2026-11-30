---
title: "Client Risk Profile Scoring"
id: kyc-risk-profile-scoring
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Wealth Compliance"
version: "2.4"
effective: 2026-01-26
review: 2027-01-26
summary: "How a client's risk tolerance and risk capacity are scored, combined by the lower-of rule with time horizon, mapped to a five-level risk profile and tested against portfolio risk for suitability."
systems: [compass]
policies: [suitability-standard]
refers_to: [kyc-risk-profile-scoring-parameters, sop-kyc-update-and-suitability]
related: [suitability-standard, ni-31-103-compliance-mapping, wealth-wealth-compliance-procedure, full-service-brokerage-operating-guide]
---

# Client Risk Profile Scoring

## Purpose and scope

This methodology explains how Juniper Bay Wealth turns a client's answers and financial circumstances into one of five risk profiles, and how that profile is used to test whether a portfolio or a recommendation is suitable. It applies to advisor-led accounts, managed portfolios and financial planning in Compass. Advisors, Wealth Compliance and the supervisory review team rely on it. The requirement to know the client and put the client's interest first comes from the Suitability and Best Interest Standard; this document defines the arithmetic.

## Formula

**Step 1. Risk tolerance score (RT).** The questionnaire has eight items, each answered on a scale of 1 to 5. Each item has a weight; weights sum to 100.

```text
RT = Σ over items ( Weight × (Answer − 1) ÷ 4 )     (0 to 100)
```

Items cover willingness to accept a loss, reaction to a 20% fall in value, experience with investments, reliance on investment income, and attitude to volatility versus growth.

**Step 2. Risk capacity score (RC).** Capacity is scored from objective factors, each scored 0 to 100 and weighted.

```text
RC = Σ over factors ( Weight × Factor score ÷ 100 )     (0 to 100)
```

Factors: time horizon, liquidity needs, income stability, net worth relative to the amount invested, and dependants.

**Step 3. Bands.** Each score maps to one of five bands (Low, Low-Medium, Medium, Medium-High, High) using the cut-offs for tolerance and for capacity in the parameter schedule. The cut-offs for capacity differ from those for tolerance.

**Step 4. The lower-of rule and horizon cap.**

```text
Profile = lowest of (RT band, RC band, Time horizon cap)
```

The time horizon cap limits the profile for short horizons.

**Step 5. Portfolio suitability test.** Each holding has a risk rating from 1 to 5 on the standard fund risk classification, which uses standard deviation ranges of 0 to 6%, 6 to 11%, 11 to 16%, 16 to 20% and above 20% over ten years.

```text
Portfolio risk = Σ (Weight × Holding risk rating)
Pass condition 1: Portfolio risk ≤ Profile level (Low = 1 ... High = 5)
Pass condition 2: Share of the portfolio in holdings rated above the profile ≤ the concentration limit
```

Holdings rated two or more bands above the profile are a separate case and need an override.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Answer | Questionnaire response | 1 to 5 | Compass |
| Weight | Item or factor weight | points | Parameter schedule |
| Factor score | Capacity factor scored from the client record | 0 to 100 | Compass |
| Holding risk rating | Product risk rating | 1 to 5 | Product shelf |
| Concentration limit | Maximum share above profile | % | Parameter schedule |

## Conventions

- The profile is reassessed at least every 12 months for managed (discretionary) accounts and every 36 months for other accounts, and promptly on a significant change in the client's circumstances, an account transfer in, or a change of advisor. These intervals are regulatory.
- A suitability review is also done on each recommendation or trade and when a product's risk rating changes.
- Scores are calculated unrounded; a score that sits exactly on a cut-off belongs to the upper band.
- The client may choose a lower profile than the calculation; the advisor may not raise a profile above the lower-of result.
- A joint account uses the lower profile of the joint owners unless the account purpose is documented separately.
- Where answers are inconsistent (for example, high tolerance and a stated need to avoid any loss), the advisor must resolve the inconsistency and record it before the score is accepted.
- Compass retains questionnaire answers and the score history.

## Worked example

Illustrative values, not current parameters. The example uses simple bands of 20 points, Low from 0 to under 20 up to High from 80 to 100.

1. Tolerance: weights 20, 15, 15, 10, 10, 10, 10, 10 and answers 4, 3, 4, 2, 3, 5, 3, 3. RT = 20 × 0.75 + 15 × 0.50 + 15 × 0.75 + 10 × 0.25 + 10 × 0.50 + 10 × 1.00 + 10 × 0.50 + 10 × 0.50 = 61.25. That is Medium-High.
2. Capacity: time horizon 80 at weight 30, liquidity 50 at 20, income stability 60 at 20, net worth 45 at 20, dependants 40 at 10. RC = 24 + 10 + 12 + 9 + 4 = 59.0. That is Medium.
3. Profile = lower of Medium-High and Medium, which is Medium (level 3), assuming the horizon cap does not bind.
4. Holdings (weight, rating): 35% rated 2, 25% rated 3, 20% rated 3, 12% rated 4 and 8% rated 5. Portfolio risk = 0.70 + 0.75 + 0.60 + 0.48 + 0.40 = 2.93, which is not above 3.
5. Holdings rated above the profile total 20% (12% rated 4 and 8% rated 5), and the 8% rated 5 is two bands above the profile. The advisor compares 20% with the concentration limit and needs an override for the rating 5 holding.

## Parameters

The calibrated parameters are the item and factor weights, the band cut-offs for tolerance and capacity, the time horizon caps, the concentration limits above the profile and the override authority by role. Current values are in the *Client Risk Profile Scoring: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Wealth Compliance owns the method. The questionnaire and the weights are reviewed annually, and changes are approved by the Wealth Investment Committee with Wealth Compliance. Compass blocks a trade that fails the suitability test unless an authorized override is recorded. Compliance tests a sample of overrides every month, and results go to the supervisory committee. Processes follow *KYC Update and Suitability* (SOP). Model changes follow the Model Risk Management Policy.

## Regulatory basis

Know-your-client and suitability determinations follow National Instrument 31-103 as amended by the client focused reforms, and the CIRO rules for investment dealers. The reforms require firms to collect risk profile, time horizon, financial circumstances and objectives, put the client's interest first, consider costs and reasonable alternatives, and meet product due diligence duties. The fund risk classification follows the Canadian Securities Administrators' methodology.

## Related documents

*Suitability and Best Interest Standard*, *NI 31-103 Compliance Mapping*, *Wealth Compliance: Trade Surveillance Alert Review Procedure*, *Full-Service Brokerage Account: Staff Operating Guide*, *KYC Update and Suitability* (SOP).
