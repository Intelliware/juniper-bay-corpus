---
title: "Direct Investing Mobile Rebuild: Programme Charter"
id: direct-investing-mobile-rebuild-charter
division: wealth
classification: internal
doc_type: programme-charter
owner: "Group Head, Wealth Management"
version: "1.0"
effective: 2026-02-23
review: 2027-02-23
summary: "Charter for the Direct Investing Mobile Rebuild: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [quay, gull, verity, mooring-idp, market-data-hub, design-system]
products: [direct-investing, jb-etfs]
policies: [digital-channel-standard, sdlc-standard, change-mgmt-standard]
committees: [digital-council, cab]
refers_to: [direct-investing-mobile-rebuild-status-report]
related: [wealth-strategy-fy2027, wealth-direct-investing-overview, direct-investing-operating-guide, direct-investing-pricing-and-parameters]
---

# Direct Investing Mobile Rebuild: Programme Charter

## Problem

The Juniper Direct Investing mobile app was built several years ago and has not kept pace with client expectations. Clients find order entry error-prone, the screens differ from the web experience, accessibility is below the group standard and performance during busy markets is inconsistent. Mobile is now the main way many clients trade, so shortcomings affect client growth, trade errors and support volumes.

## Objectives

1. Deliver a new mobile app for Juniper Direct Investing on a modern, maintainable codebase.
2. Cut order entry errors with clearer order screens, better confirmation steps and safeguards on unusual orders.
3. Meet the *Digital Channel Security and Accessibility Standard* and the group design system.
4. Improve reliability and response time at peak market volumes.
5. Support growth in the number of active clients and the use of Juniper Bay ETFs.
6. Retire the legacy app once clients have moved.

## Scope

In scope: the new iOS and Android app, changes to Quay APIs, biometric sign-in through Verity and Mooring, streaming quotes from Ticker, use of the Spindrift design system and the Gull channel services, migration and communications for existing clients, and retirement of the legacy app. Out of scope: new product types, advice features and changes to pricing.

## Milestones

| Milestone | Target |
|---|---|
| Design gate | FY2026 Q4 |
| Closed beta | FY2027 Q1 |
| Open beta | FY2027 Q2 |
| General release | FY2027 Q2 |
| Legacy retirement | FY2027 Q3 |

Dates, budget and status are in the *Direct Investing Mobile Rebuild: Steering Committee Status Report*, which is confidential to Wealth.

## Governance

The Group Head, Wealth Management is the sponsor, with the Head of Direct Investing as programme owner and the Chief Digital Officer's delegate as a member of the steering committee. The Digital Product Council reviews the experience design. The programme follows the Secure Software Development Standard and the Technology Change Management Standard.

## Dependencies

- Quay API upgrades and capacity.
- Mooring and Verity for sign-in.
- Ticker market data streaming.
- Spindrift components and Gull services.
- Wealth Compliance review of any new client-facing disclosure.

## Risks

1. Accessibility defects delay beta.
2. Market data load is higher than expected.
3. Client adoption of the new app is slow.
4. A control for unusual orders is weakened by the redesign and increases error losses.

Risks and mitigations are recorded in the programme risk register.
