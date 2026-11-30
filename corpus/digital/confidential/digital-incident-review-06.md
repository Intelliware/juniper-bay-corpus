---
title: "Wavelength Ineligible Offer Display: Post-Incident Review"
id: digital-incident-review-06
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-10-02
summary: "Post-incident review of the 18 September 2026 incident in which Wavelength showed a pre-approved lending banner to clients who did not meet the offer rules."
systems: [wavelength, gull, webbank, pilot]
policies: [incident-mgmt-standard, fair-treatment]
related: [wavelength-system-overview, digital-quarterly-review-fy2026-q4, digital-council-minutes-2026-09, digital-personalization-and-digital-marketing-procedure]
---

# Wavelength Ineligible Offer Display: Post-Incident Review

## Summary

On 18 September 2026 a Wavelength campaign for pre-approved personal line of credit increases was published with an audience built from an out-of-date eligibility list. 21,600 clients saw the banner in Gull or Shorefront although they no longer met the offer rules, mostly because of recent missed payments or an open collections arrangement. The banner was live for 156 minutes. No credit was granted without a normal decision: clients who clicked were taken to an application assessed by Pilot, which declined most of them. The incident was classified Severity 3 with a conduct dimension.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 09:20 | Campaign published to the scheduled audience |
| 10:48 | The contact centre reports a client who was surprised to see an offer while on a payment plan |
| 11:05 | Personalization and Digital Marketing confirms the audience list was generated from the August refresh |
| 11:56 | Campaign paused in Wavelength; banners withdrawn from both channels |
| 12:16 | All banners cleared; client list extracted for review |

## Client impact

21,600 clients saw the offer. Of the clients who clicked and applied, most were declined by Pilot. The conduct concern was that a client who is struggling to repay may be encouraged to borrow more. Retail Credit Risk Strategy and Collections and Recoveries reviewed the list, and the clients with an active arrangement were sent a clarifying message through the contact centre.

## Root cause

The audience was assembled from a daily eligibility feed that, because of a pipeline fault, had not refreshed since 21 August; the feed showed no failure alarm. Wavelength treated the stale data as valid. The campaign set-up did not require the product owner to sign off the eligibility rule, and there was no real-time check against Pilot at the point of display.

## What went well

- The contact centre escalated in under two hours.
- Pausing the campaign was quick once the facts were confirmed.
- No credit was granted without a normal decision.

## What did not go well

- A stale feed produced no alarm.
- Product ownership of eligibility rules was not enforced, despite the condition in the May Council meeting.
- It took almost an hour between confirming the cause and pausing the campaign.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add freshness alarms to every eligibility feed | Head of Digital Product Analytics | 2026-10-23 |
| Require named product owner approval of eligibility rules in campaign set-up | Head of Personalization and Digital Marketing | 2026-10-30 |
| Check eligibility in real time at the point of display for credit offers | Head of Personalization and Digital Marketing | 2026-12-04 |
| Conduct review and report to the Digital Product Council | Head of Personalization and Digital Marketing | 2026-11-19 |
