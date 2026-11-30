---
title: "Digital Adoption and Engagement Measures: Parameter Schedule"
id: digital-adoption-metrics-parameters
division: digital
classification: confidential:digital
doc_type: parameter-schedule
owner: "Head of Digital Product Analytics"
version: "2.2"
effective: 2026-08-01
review: 2027-08-01
summary: "FY2027 targets for digital adoption and engagement measures and the technical thresholds used to calculate sessions, ratings and crash alerts."
systems: [gull, webbank, tributary]
policies: [digital-channel-standard]
refers_to: [digital-adoption-metrics, digital-strategy-fy2027]
related: [digital-adoption-metrics, digital-strategy-fy2027, digital-business-plan-fy2027, digital-quarterly-review-fy2026-q4]
---

# Digital Adoption and Engagement Measures: Parameter Schedule

## Purpose and status

This schedule holds the FY2027 targets and calculation thresholds named in *Digital Adoption and Engagement Measures*. It is confidential to Digital Banking. The Digital Product Council approved the targets in September 2026 as part of the *Digital Banking Strategy FY2027*, and Digital Product Analytics loads the thresholds into the Tributary jobs. Four targets are set in the strategy and are listed here so that the whole scorecard can be read in one place.

## Targets and thresholds

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| FY2027 digitally active client rate | 81.4% of eligible personal clients | 2026-11-01 | 79.0% (FY2026) | Digital Product Council | Continues the steady rise in logins by older clients |
| FY2027 mobile active client rate | 72.8% of eligible personal clients | 2026-11-01 | 69.5% (FY2026) | Digital Product Council | Passkeys and the app rebuild are expected to lift Gull use |
| FY2027 app rating target | 4.45 average across the app stores | 2026-11-01 | 4.30 (FY2026) | Digital Product Council | Reflects the rebuilt app experience |
| FY2027 onboarding stage target, started to identity verified | 87.5% | 2026-11-01 | 85.0% | Digital Product Council | Better document capture |
| FY2027 onboarding stage target, verified to submitted | 92.0% | 2026-11-01 | 91.0% | Digital Product Council | Fewer abandoned forms |
| FY2027 onboarding stage target, submitted to completed | 92.7% | 2026-11-01 | 92.0% | Digital Product Council | Fewer manual reviews; the three stages give the overall completion target |
| Session inactivity timeout | 25 minutes | 2026-08-01 | 30 minutes | Head of Digital Product Analytics | Matches the security timeout in the channel standard |
| Minimum session length | 4 seconds | 2026-08-01 | 3 seconds | Head of Digital Product Analytics | Removes operating-system restarts |
| Minimum ratings before an app rating is published | 250 ratings | 2026-08-01 | 100 ratings | Head of Digital Product Analytics | Avoids unstable ratings after a new release |
| Crash alert threshold for a release | Crash-free sessions below 99.62% over 24 hours | 2026-08-01 | 99.50% | Head of Digital Product Analytics | Opens an incident review for the release |

The Digital Banking Strategy FY2027 targets that apply to the same methodology are: 8.62 million Gull monthly active users, 62.5% of new-to-bank accounts opened digitally, a Gangway application completion rate of 74.6% and crash-free sessions of 99.87%. They are registered with the strategy and not changed here.

## Review triggers

Digital Product Analytics reviews the schedule every year and sooner when:

- The monthly scorecard shows a measure more than 2 percentage points behind the straight-line path to its target for two months.
- The Mobile App Platform Rebuild changes session or crash reporting so that the thresholds no longer apply.
- An app store changes how ratings are calculated or displayed.
- The Digital Product Council approves a change to the strategy targets.

## Worked example with current values

Use the month in the methodology example: 11,200,000 eligible personal clients, 8,960,000 digitally active and 7,840,000 mobile active.

1. Digitally active rate = 80.0%, which is 1.4 percentage points below the 81.4% target, or about 156,800 clients.
2. Mobile active rate = 70.0%, which is 2.8 percentage points below the 72.8% target, or about 313,600 clients.
3. The funnel converts 86.0%, 92.4% and 93.6% by stage, against stage targets of 87.5%, 92.0% and 92.7%. The first stage is 1.5 points short and the other two are ahead. The product of the three targets is 87.5% x 92.0% x 92.7% = 74.6%, the overall completion target.
4. The app rating of 4.22 is published because the 10,200 ratings exceed the 250 minimum. It is 0.23 below the 4.45 target.
5. A release with 99.55% crash-free sessions over 24 hours is below the 99.62% alert threshold, so an incident review opens.
