---
title: "Cash Management Portal Replatform: Programme Charter"
id: cash-management-portal-replatform-charter
division: commercial
classification: internal
doc_type: programme-charter
owner: "Group Head, Business and Commercial Banking"
version: "1.2"
effective: 2026-09-10
review: 2027-09-11
summary: "Why Cash Management Portal Replatform exists, its scope, milestones, governance, dependencies and risks."
systems: [portside, mooring-idp, beacon, current, tidewater]
policies: [change-mgmt-standard, digital-channel-standard, access-control-standard]
refers_to: [cash-management-portal-replatform-status-report]
related: [cash-management-portal-replatform-status-report, commercial-strategy-fy2027, commercial-cash-management-services-overview, commercial-cash-management-services-procedure]
---

# Cash Management Portal Replatform: Programme Charter

## Background and problem

Portside is the business online banking and cash management portal used by every commercial and many small business clients. Its interface is dated, its integrations are brittle and every new feature takes months. Clients are asking for modern APIs, better reporting and faster onboarding. The existing platform also depends on interfaces that Technology wants to retire.

## Objectives

1. Replace the Portside user experience with a modern responsive portal that meets the Digital Channel Security and Accessibility Standard.
2. Offer APIs for payments, balances and reporting so that clients can integrate their treasury and accounting systems.
3. Migrate every client in planned waves without loss of service.
4. Retire the legacy interfaces and reduce run costs.

## Scope

**In scope**

- New Portside user interface and services layer
- Migration of clients and their entitlements in waves
- Integration with Mooring authentication, Current, Beacon and the account systems
- APIs through Causeway
- Client communication, training and support readiness

**Out of scope**

- Changes to payment rails owned by Juniper Bay Payments
- Merchant Services terminals and acquiring
- Consumer online banking

## Milestones

| Milestone | Target date |
|---|---|
| Design and architecture approved | March 2026 |
| Migration wave 1, internal clients | April 2026 |
| Migration wave 2, small business clients | August 2026 |
| Migration wave 3, mid-market clients | April 2027 |
| Retire legacy Portside interfaces | September 2027 |

Dates are planning dates and are reported against in the steering committee status report, *Cash Management Portal Replatform: Steering Committee Status Report*, which is confidential.

## Governance

- **Sponsor:** Group Head, Business and Commercial Banking.
- **Programme director:** appointed from Business and Commercial Banking, with a technology lead from Application Engineering.
- **Steering committee:** meets monthly; approves scope, budget, schedule and phase gates.
- **Architecture Review Board:** approves the target architecture and integration design.
- **Change Advisory Board:** approves production releases under the Technology Change Management Standard.
- **New Product Approval Committee:** informed of changes that alter client-facing products under the New Product and Initiative Approval Policy.

## Dependencies

- Mooring authentication upgrade
- Payments change windows for Current
- Fraud monitoring models in Beacon for new channels
- Availability targets for tier 1 systems under the Business Continuity and Disaster Recovery Standard

## Risks

- Migration errors disrupting client payments.
- Clients with bespoke file formats delay migration.
- Security issues in new API exposure.

## Success measures

- No increase in payment incidents during migration
- Client satisfaction with the portal
- Share of clients using APIs
- Retirement of legacy interfaces on schedule

## Approval

This charter was approved by the steering committee and the Chief Operating and Technology Officer. Changes to scope or objectives need steering committee approval and a charter revision.
