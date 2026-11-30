---
title: "Digital Adoption and Engagement Measures"
id: digital-adoption-metrics
division: digital
classification: internal
doc_type: calculation-methodology
owner: "Head of Digital Product Analytics"
version: "2.2"
effective: 2026-08-01
review: 2027-08-01
summary: "Definitions and calculation rules for digitally active clients, mobile active clients, digital sales share, the onboarding conversion funnel, crash-free sessions and app rating."
systems: [gull, webbank, tributary]
policies: [digital-channel-standard]
refers_to: [digital-adoption-metrics-parameters, digital-strategy-fy2027]
related: [digital-adoption-metrics-parameters, digital-digital-product-analytics-overview, gull-system-overview, onboard-system-overview, digital-onboarding-product-sheet]
---

# Digital Adoption and Engagement Measures

## Purpose and scope

This methodology defines the measures Digital Banking uses to say how many clients use its channels, how well the channels work and how well they sell. It covers digitally active clients, mobile active clients, monthly active users of the Gull mobile app, digital sales share, the Gangway onboarding funnel, crash-free sessions and app store rating. Digital Product Analytics calculates them in Tributary from Gull and Shorefront event data, the Digital Product Council reviews them each month, and the Chief Digital Officer reports them in the business reviews. The same definitions are used in planning and in results, so that a target and its outcome mean the same thing. The FY2027 targets are confidential and are held in a separate schedule.

## Formula

```text
Digitally active clients (rate) =
    Clients with at least 1 authenticated login to Gull or Shorefront in the last 90 days
    / Eligible personal clients

Mobile active clients (rate) =
    Clients with at least 1 authenticated Gull login in the last 90 days
    / Eligible personal clients

Gull monthly active users (MAU) =
    Distinct clients with at least 1 authenticated Gull session in the calendar month

Digital sales share =
    New-to-bank accounts opened through Gull, Shorefront or Gangway
    / All new-to-bank accounts opened in the period

Onboarding conversion (Gangway) =
    Applications completed (approved and account created) / Applications started
    Stage conversion = Clients reaching a stage / Clients reaching the previous stage

Crash-free sessions = 1 - (Sessions ending in a crash / Total sessions)

App rating = SUM(stars x number of ratings) / SUM(number of ratings), per app store,
             for the current major version
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Eligible personal clients | Personal clients with at least one open deposit or credit product at period end, excluding deceased and flagged accounts | Count | Tributary client dimension |
| Authenticated login | A successful sign-in with a password, passkey or biometric that creates a session | Count | Mooring identity logs |
| Session | A period of app or site use ended by the inactivity timeout, sign-out or a crash | Count | Gull and Shorefront telemetry |
| New-to-bank account | First account opened by a client with no product in the previous 12 months | Count | Tributary |
| Crash | An unhandled error that closes the app | Count | Gull crash reporting |
| Stars | Rating from 1 to 5 left by a user in an app store | Number | App store feeds |

## Conventions

- **Unique clients:** a client is counted once, however many devices or channels they use. A joint account counts its holders separately.
- **90-day window:** the window ends on the last day of the measurement month and includes that day. A client who logs in only on the first day of the window is counted.
- **Eligibility** is determined at the end of the measurement period, not the start. Clients who joined during the window are in the denominator and count if they logged in.
- **Business clients** are measured separately and are not part of the personal rates. Business sessions in Portside are reported by Business and Commercial Banking.
- **Bots and test accounts:** automated traffic and staff test accounts are removed before counting, using the filter list that Digital Product Analytics maintains.
- **Crash-free sessions** use the current major version and exclude sessions shorter than the minimum session length that end in a forced restart by the operating system.
- **App rating:** only ratings from the last 90 days count towards the displayed rating, and ratings below a minimum count are not published. Reviews that are removed by an app store are removed from the calculation after the next refresh.
- **Rounding:** percentages are shown to one decimal place, except crash-free sessions, which are shown to two decimals, and app rating, which is shown to two decimals.
- **Restatement:** a definition change restates the past 12 months. A correction to data is applied to the month in which the event occurred.

## Worked example

Illustrative values, not current parameters. At the end of a month there are 11,200,000 eligible personal clients. Of these, 8,960,000 logged in to Gull or Shorefront in the last 90 days, and 7,840,000 logged in to Gull.

1. Digitally active rate = 8,960,000 / 11,200,000 = 80.0%.
2. Mobile active rate = 7,840,000 / 11,200,000 = 70.0%.
3. The bank opened 52,000 new-to-bank accounts in the month, 30,840 of them digitally. Digital sales share = 30,840 / 52,000 = 59.3%.
4. A funnel of 100,000 applications started reaches 86,000 identity verification passes, 79,500 submissions and 74,400 completed applications. Conversion is 74.4% overall, and stage conversions are 86.0%, 92.4% and 93.6%.
5. Gull records 48,200,000 sessions with 38,600 crashes. Crash-free sessions = 1 - 38,600 / 48,200,000 = 99.92%.
6. Of 10,200 recent ratings, 6,200 are five stars, 2,100 four, 700 three, 300 two and 900 one. App rating = (31,000 + 8,400 + 2,100 + 600 + 900) / 10,200 = 4.22.

## Parameters

The calibrated parameters are the FY2027 targets for each measure, the session inactivity timeout, the minimum session length, the minimum number of ratings before a rating is published and the threshold for the crash alert. Current values are in the *Digital Adoption and Engagement Measures: Parameter Schedule*. Targets for monthly active users, digital sales share, onboarding completion and crash-free sessions also appear in the confidential Digital Banking Strategy FY2027.

## Controls and governance

The Head of Digital Product Analytics owns the definitions, and the Digital Product Council approves any change. Calculations run in Tributary under the Data Governance Policy, with lineage back to Gull, Shorefront and Gangway event streams. Digital Product Analytics reconciles the digitally active count to the client master each month, and Internal Audit reviews the measures that appear in external communications. Measures that appear in public material, such as client counts, are reviewed by Investor Relations before release.

## Regulatory basis

Collection of usage data follows PIPEDA and the Enterprise Privacy Policy, and the measures use pseudonymised identifiers. Accessibility and security expectations for the channels follow the *Digital Channel Security and Accessibility Standard* and the Accessible Canada Act.

## Related documents

*Digital Product Analytics: Unit Overview*, *Gull System Overview*, *Gangway System Overview*, *Open an account online*, *Digital Banking Strategy FY2027*.
