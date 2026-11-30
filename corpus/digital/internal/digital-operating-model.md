---
title: "Digital Banking Operating Model"
id: digital-operating-model
division: digital
classification: internal
doc_type: operating-model
owner: "Chief Digital Officer"
version: "2.0"
effective: 2026-10-05
review: 2027-10-05
summary: "How Digital Banking is organized: its units, reporting lines by role, forums, working relationships with Technology, Risk and Compliance, and the systems it relies on."
systems: [gull, webbank, onboard, verity, api-gateway, open-banking, wavelength, design-system, notify]
policies: [digital-channel-standard, new-product-approval, change-mgmt-standard]
refers_to: [digital-strategy-fy2027, digital-business-plan-fy2027]
related: [digital-overview, digital-council-terms-of-reference, digital-channel-standard, digital-mobile-banking-overview, digital-digital-product-analytics-overview]
---

# Digital Banking Operating Model

## Purpose

This document explains how Digital Banking is organized and how it works with the rest of Juniper Bay. Digital Banking is the division that owns the bank's digital channels: the Gull mobile app, Shorefront online banking, Gangway account opening, Openwater open banking, Wavelength personalization and the Spindrift design system. The division's direction for FY2027 is in the confidential *Digital Banking Strategy FY2027* and its money in the *Digital Banking Business Plan and Budget FY2027*.

## Structure

The Chief Digital Officer leads the division and reports to the President and Chief Executive Officer. Seven units report through the Chief Digital Officer, each led by a head:

| Unit | Head | Mandate | Main systems |
|---|---|---|---|
| Mobile Banking | Head of Mobile Banking | The app and notifications | Gull, Signal Flag |
| Online Banking | Head of Online Banking | The web channel | Shorefront |
| Digital Onboarding and Identity | Head of Digital Onboarding and Identity | Account opening and identity | Gangway, Verity |
| Open Banking (consumer-driven banking) | Head of Open Banking (consumer-driven banking) | Consent and data sharing | Openwater |
| Personalization and Digital Marketing | Head of Personalization and Digital Marketing | Offers, messaging and campaigns | Wavelength |
| Design System and Accessibility | Head of Design System and Accessibility | Components and accessibility | Spindrift |
| Digital Product Analytics | Head of Digital Product Analytics | Measurement and insight | Tributary datasets |

The Head of Digital Products, Digital Banking, and the Head of Open banking Products own product management across the units. The Chief Digital Officer's office also holds finance, programme management and vendor management.

## Forums

- **Digital Product Council** (monthly): approves the roadmap, programme tranches, major product changes and risk acceptances. Its terms are in *Digital Product Council: Terms of Reference*.
- **Programme steering committees** for Open Banking Launch, Mobile App Platform Rebuild and Digital Identity and Passkeys, which meet monthly and report to the Council.
- **Weekly release and incident review**, chaired by the Head of Mobile Banking and Head of Online Banking in rotation.
- **Accessibility and design review**, run by Design System and Accessibility, which every channel feature must pass.

## Working with other divisions

| Partner | How we work together |
|---|---|
| Technology and Operations | Technology owns Causeway engineering standards, Skyward, Mooring, Slipway and cyber security. The Head of Enterprise Architecture runs Causeway on Digital Banking's behalf. Incidents follow the *Technology and Cyber Incident Management Standard*. |
| Risk Management | Operational Risk reviews digital risks; Model Risk Management reviews Wavelength models; Third-Party Risk Management oversees Verity and other providers. New products go through the New Product Approval Committee. |
| Compliance | The Privacy Office approves consent and use-of-data designs; the Chief Compliance Officer's teams review disclosures and accessibility obligations. |
| Personal Banking and other business divisions | They own the products; Digital Banking owns the channel experience. Each product owner owns eligibility rules and content accuracy. |
| Payments | Fraud Operations and Beacon decision payments and alerts in the channels. |

## Operating principles

1. **One backlog per channel.** Each unit keeps one prioritized backlog, shared with product owners in the businesses.
2. **Build on shared platforms.** Teams use Spindrift, Causeway and Mooring rather than building their own.
3. **Accessible and secure by default.** The *Digital Channel Security and Accessibility Standard* is a release gate, not a review afterwards.
4. **Measure the outcome.** Each feature has a defined metric, owned by Digital Product Analytics.
5. **Resilience is a feature.** Gull, Shorefront and Causeway are tier 1; recovery tests are scheduled each year.

## Systems

Digital Banking owns nine systems, listed in the systems directory. The recovery arrangements for seven of them are held in confidential recovery plans.
