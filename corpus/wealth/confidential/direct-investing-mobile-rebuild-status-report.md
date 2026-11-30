---
title: "Direct Investing Mobile Rebuild: Steering Committee Status Report"
id: direct-investing-mobile-rebuild-status-report
division: wealth
classification: confidential:wealth
doc_type: programme-status
owner: "Group Head, Wealth Management"
version: "1.0"
effective: 2026-09-30
summary: "Steering committee status of the Direct Investing Mobile Rebuild as of September 2026: budget, RAG, milestones, risks and decisions."
systems: [quay, gull, verity, mooring-idp, market-data-hub, design-system, ballast]
products: [direct-investing]
policies: [digital-channel-standard]
refers_to: [direct-investing-mobile-rebuild-charter]
related: [direct-investing-mobile-rebuild-charter, wealth-direct-investing-overview, direct-investing-pricing-and-parameters, wealth-quarterly-review-fy2026-q4]
---

# Direct Investing Mobile Rebuild: Steering Committee Status Report

## Status summary

Reporting date: 30 September 2026. Overall status: **Green**. The design gate was passed in September, the beta build is in test and spend is on budget. The programme rebuilds the Juniper Direct Investing mobile app on Quay, using the Spindrift design system. See *Direct Investing Mobile Rebuild: Programme Charter*.

## Budget and spend

| Measure | Amount |
|---|---|
| Approved total budget | CAD 26.9 million |
| Spend to date (inception to 30 September 2026) | CAD 17.8 million |
| Forecast at completion | CAD 26.9 million |
| Contingency remaining | CAD 1.6 million |

Spend is 66% of budget against 67% of planned scope. Contingency is held by the Head of Direct Investing and drawn only with steering committee agreement.

## RAG by dimension

| Dimension | RAG |
|---|---|
| Scope | Green |
| Schedule | Green |
| Cost | Green |
| Risk and controls | Amber (accessibility testing findings) |
| Quality | Green |

## Targets

- Crash-free sessions: target 99.7% in the beta; the current build is 99.5%.
- Trade-error losses: target below CAD 1.5 million a year after launch (FY2026 was well above this).
- Beta cohort: 12,000 clients invited, 8,300 active.

## Milestones

| Milestone | Date | Status |
|---|---|---|
| Design gate passed | 2026-09-09 | Complete |
| Closed beta starts | 2026-11-02 | On track |
| Open beta | 2027-01-18 | On track |
| General release to all clients | 2027-03-22 | On track |
| Retirement of the legacy mobile app | 2027-06-30 | Planned |

## Risks and issues

1. **Accessibility.** Testing against the *Digital Channel Security and Accessibility Standard* found 17 screen reader defects; all are scheduled before the closed beta.
2. **Market data.** The Ticker market-data feed must support the new streaming quotes; a load test is planned for October.
3. **Identity.** Biometric sign-in uses Verity and the Mooring identity platform; the integration passed penetration testing with two medium findings under remediation.
4. **Order confirmation control.** The CAD 485,000 confirmation threshold is carried over from the current app; the Chief Risk Officer's delegate has asked for a risk review before release.

## Decisions needed

1. Approve the closed beta start on 2026-11-02 despite the open accessibility defects, provided all severe defects are fixed.
2. Agree to keep the existing confirmation control for the first release and defer redesign to the second.

## Next review

The next report goes to the steering committee in December 2026.
