---
title: "Client Risk Profile Scoring: Parameter Schedule"
id: kyc-risk-profile-scoring-parameters
division: wealth
classification: confidential:wealth
doc_type: parameter-schedule
owner: "Head of Wealth Compliance"
version: "2.4"
effective: 2026-01-26
review: 2026-07-27
summary: "Current score bands, time horizon caps, concentration limits and override authority for client risk profile scoring."
systems: [compass]
policies: [suitability-standard]
refers_to: [kyc-risk-profile-scoring]
related: [suitability-standard, full-service-brokerage-pricing-and-parameters, wealth-investment-committee-minutes-2026-05]
supersedes: [kyc-risk-profile-scoring-parameters-v1]
---

# Client Risk Profile Scoring: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values for *Client Risk Profile Scoring*. It is confidential to Wealth Management because the cut-offs, if known, could be used to answer the questionnaire to reach a chosen profile. Compass carries a copy of every value, and the Head of Wealth Compliance confirms the match after every change. The questionnaire weights are held in the Compass configuration and approved with this schedule.

## Score bands

| Band | Tolerance score | Capacity score |
|---|---|---|
| Low | 0 to 23 | 0 to 27 |
| Low-Medium | 24 to 41 | 28 to 44 |
| Medium | 42 to 59 | 45 to 62 |
| Medium-High | 60 to 77 | 63 to 81 |
| High | 78 to 100 | 82 to 100 |

Effective 2026-01-26; approved by the Wealth Investment Committee. Previous tolerance cut-offs were 20, 40, 60 and 80, and capacity cut-offs 25, 45, 65 and 85. The change followed a calibration against client outcomes after the client focused reforms, which showed that clients near the old cut-offs more often chose to lower their profile. The questionnaire weights are 20, 15, 15, 10, 10, 10, 10 and 10, and the capacity factor weights are 30 (time horizon), 20, 20, 20 and 10.

## Other parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Time horizon cap: Low | horizon under 30 months | 2026-01-26 | under 24 months | Wealth Investment Committee | Short horizons cannot absorb a typical drawdown |
| Time horizon cap: Medium | horizon under 66 months | 2026-01-26 | under 60 months | Wealth Investment Committee | Same |
| Concentration limit, holdings one band above profile | 14.5% of the portfolio | 2026-01-26 | 20% | Head of Wealth Compliance | Tightens use of above-profile holdings |
| Single issuer limit (excluding government and index funds) | 18.5% of the portfolio | 2026-01-26 | 20% | Head of Wealth Compliance | Aligns with fund diversification practice |
| Holdings two bands above profile | not permitted without an override | 2026-01-26 | permitted up to 5% | Head of Wealth Compliance | Removes an ambiguity found in reviews |
| Override authority, Regional Director, Wealth | above-profile holdings up to 19.5% | 2026-01-26 | 25% | Head of Wealth Compliance | Reduces reliance on overrides |
| Override authority, Head of Wealth Compliance | above-profile holdings up to 29.5% | 2026-01-26 | 35% | Chief Compliance Officer | Senior approval for large exceptions |

Beyond 29.5% an override is not available. An advisor has no authority to override. Every override is recorded in Compass with the client's signed acknowledgement of the added risk.

## Review triggers

Reviewed every six months. An earlier review follows a finding in supervisory testing that more than a tenth of tested overrides lacked documentation, an update to the fund risk classification method, a change in the client focused reforms requirements, or a complaint trend relating to the questionnaire.

## Worked example with current values

A client scores a tolerance of 61.25 and a capacity of 59.0 with a time horizon of 5 years (60 months).

- Tolerance 61.25 falls in Medium-High (60 to 77). Capacity 59.0 falls in Medium (45 to 62).
- The horizon is under 66 months, which caps the profile at Medium. The lower of the three is Medium.
- The portfolio holds 35% rated 2, 28% rated 3, 22% rated 3 and 15% rated 4. Portfolio risk = 0.70 + 0.84 + 0.66 + 0.60 = 2.80, within level 3.
- The 15% rated 4 is one band above the profile and exceeds the 14.5% limit by 0.5 percentage points. The Regional Director, Wealth can approve up to 19.5%, so the advisor records an override request. No holding is rated 5.

## Governance

Changes are proposed by the Head of Wealth Compliance, reviewed by the Wealth Investment Committee and approved as shown. Staff must not share cut-offs with clients or in marketing material.
