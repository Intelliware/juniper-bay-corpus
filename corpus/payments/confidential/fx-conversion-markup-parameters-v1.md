---
title: "Foreign Exchange Conversion Rate and Markup: Parameter Schedule (superseded)"
id: fx-conversion-markup-parameters-v1
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Payments Operations"
version: "2.0"
effective: 2025-12-01
review: 2026-06-01
summary: "Superseded version of the Foreign Exchange Conversion Rate and Markup: Parameter Schedule, in force from 2025-12-01 until 2026-06-01."
systems: [flux-fx, current, cardinal]
policies: [payments-risk-policy]
refers_to: [fx-conversion-markup-parameters, fx-conversion-markup, international-wire-pricing-and-parameters]
related: [fx-conversion-markup-parameters, international-wire-pricing-and-parameters, fx-services-pricing-and-parameters, payments-risk-policy-limits-schedule]
superseded_by: fx-conversion-markup-parameters
---

# Foreign Exchange Conversion Rate and Markup: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-12-01 until 2026-06-01. It was replaced by the *Foreign Exchange Conversion Rate and Markup: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-06-01. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose and status

This schedule held the calibrated values that the methodology *Foreign Exchange Conversion Rate and Markup* names. It is confidential to Juniper Bay Payments. The values are loaded into Flux, and Payments Operations confirms the Flux configuration against this schedule after every change. Corporate and institutional mark-ups are set by Capital Markets in *Foreign Exchange Services: Pricing and Risk Parameters* and are not repeated here.

## Parameter values

| Parameter | Value | Effective | Approving body |
|---|---|---|---|
| Retail exchange markup, CAD equivalent under CAD 5,000 | 2.10% | 2025-12-01 | Payments Risk Committee |
| Retail exchange markup, CAD 5,000 to 24,999.99 | 1.45% | 2025-12-01 | Payments Risk Committee |
| Retail exchange markup, CAD 25,000 to 99,999.99 | 0.95% | 2025-12-01 | Payments Risk Committee |
| Retail exchange markup, CAD 100,000 and above | 0.70% | 2025-12-01 | Payments Risk Committee |
| Commercial conversion markup, under CAD 250,000 | 0.52% | 2025-12-01 | Payments Risk Committee |
| Commercial conversion markup, CAD 250,000 and above | 0.34% | 2025-12-01 | Payments Risk Committee |
| Weekend widening | 0.30 percentage points | 2025-12-01 | Payments Risk Committee |
| Display refresh, online and mobile | 30 seconds | 2025-12-01 | Head of Payments Operations |
| Locked quote life | 90 seconds | 2025-12-01 | Head of Payments Operations |
| Branch rate board refresh | every 15 minutes | 2025-12-01 | Head of Payments Operations |
| Commercial portal refresh | 45 seconds | 2025-12-01 | Head of Payments Operations |

The card conversion markup is the public 2.5% and is not a calibrated parameter. The wire markup and its discount ladder are held in *Outgoing and incoming international wire: Pricing and Risk Parameters*; the schedule above does not change them.

## Review triggers

The Head of Payments Operations reviews these values at least once a year, and sooner when:

- Monthly FX markup revenue differs from plan by more than 8% for two consecutive months.
- A competitor move or a client complaint pattern suggests a tier is mispriced.
- Flux reports a stale-rate alert on more than 0.5% of quotes in a month.
- Capital Markets changes its corporate mark-ups so that the commercial tiers are no longer above them.
