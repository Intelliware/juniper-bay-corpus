---
title: "Mobile App Platform Rebuild: Programme Charter"
id: mobile-app-platform-rebuild-charter
division: digital
classification: internal
doc_type: programme-charter
owner: "Chief Digital Officer"
version: "1.2"
effective: 2026-01-19
review: 2027-01-19
summary: "Programme charter for the Mobile App Platform Rebuild: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [gull, api-gateway, design-system, notify, mooring-idp, wavelength]
products: [mobile-app]
policies: [digital-channel-standard, sdlc-standard]
refers_to: [mobile-app-platform-rebuild-status-report]
related: [gull-system-overview, digital-mobile-banking-overview, digital-strategy-fy2027, digital-identity-and-passkeys-charter]
---

# Mobile App Platform Rebuild: Programme Charter

## Problem and purpose

The Gull app was built over a number of years on two largely separate code bases and a backend that grew by accretion. Release cycles are constrained by the effort of making every change twice, performance on older devices is uneven, and accessibility behaviour differs between platforms. The Mobile App Platform Rebuild replaces the app shell and backend-for-frontend layer so that Gull can change faster, run more cheaply and be more reliable.

## Objectives

1. Deliver a single cross-platform app shell with native modules where needed.
2. Replace the backend-for-frontend with a simpler, observable service that depends on fewer back-end calls.
3. Adopt Spindrift mobile components throughout, with accessibility conformance as a release gate.
4. Improve startup time and crash-free sessions measurably.
5. Make resilience a design property, including independent failover for the status banner and feature flags.
6. Retire the legacy app and backend without disruption to clients.

## Scope

**In scope:** the app shell; the backend-for-frontend; navigation and the shared component layer; sign-in and biometric module; push registration; the client journey monitor; migration of clients in stages; retirement of the legacy components.

**Out of scope:** new product features beyond parity (these are delivered by product squads on the new platform); changes to Causeway, Mooring and Tidewater beyond what the rebuild requires; a business banking app.

## Milestones

| Milestone | Planned |
|---|---|
| Design complete | January 2026 |
| Build start | June 2026 |
| Biometric sign-in module | October 2026 |
| Staff pilot | December 2026 |
| Staged client release begins | March 2027 |
| Legacy app retired | September 2027 |

The current forecast, with budget, is in the confidential *Mobile App Platform Rebuild: Steering Committee Status Report*.

## Governance

The programme director reports to the Head of Mobile Banking and the Chief Digital Officer. A steering committee meets monthly and reports to the Digital Product Council, which releases funding in tranches at stage gates. The Architecture Review Board approves the target architecture, and the Technology and Cyber Risk Committee is informed of the security design.

## Dependencies

- **Causeway** and **Mooring** for every call and the sign-in journey.
- **Spindrift** mobile components.
- **Signal Flag** for push and the capacity for staged release.
- **Digital Identity and Passkeys** for the biometric and passkey sign-in module.
- **Skyward** for cloud capacity and **Shipwright** for pipelines.

## Risks

| Risk | Response |
|---|---|
| Biometric module delayed by the passkeys programme | Joint plan; independent decoupling where possible |
| Older devices cannot support the new shell | Support matrix and fallback for legacy devices |
| Staged release creates support load | Pilot with staff; scripts for the contact centre |
| Cloud cost of test environments | Cost reporting by feature and a shutdown policy |
| Accessibility regressions in new screens | Conformance gate in the pipeline |
