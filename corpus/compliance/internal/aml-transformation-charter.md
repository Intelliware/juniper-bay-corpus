---
title: "AML Transformation: Programme Charter"
id: aml-transformation-charter
division: compliance
classification: internal
doc_type: programme-charter
owner: "Chief Compliance Officer"
version: "1.2"
effective: 2026-02-09
review: 2027-02-09
summary: "Programme charter for AML Transformation: problem, objectives, scope, milestones, governance, systems, dependencies and risks."
systems: [undertow, kyc-hub, tidewater, current, ballast, breakwater, verity, tributary]
policies: [aml-atf-policy, kyc-standard]
committees: [aml-committee]
refers_to: [aml-transformation-status-report]
related: [aml-atf-policy, kyc-standard, compliance-strategy-fy2027, aml-committee-terms-of-reference, compliance-financial-intelligence-unit-overview]
---

# AML Transformation: Programme Charter

## Problem statement

The group's AML monitoring and client due diligence tooling grew by entity. Wealth products are monitored by a different scenario library from deposits and payments; periodic reviews depend on legacy paper files and a spreadsheet used to override risk ratings; and analysts spend too much time on alerts that do not lead to cases. The result is a growing backlog of periodic reviews, uneven detection coverage and heavy manual effort in the Financial Intelligence Unit. The Chief Anti-Money Laundering Officer reported these weaknesses to the AML/ATF Oversight Committee and the Risk Committee of the Board.

## Objectives

1. One scenario library on Undertow that covers Tidewater, Current and Ballast data and is documented, back-tested and tunable.
2. A periodic review and risk rating workflow in Mariner KYC that retires the override spreadsheet and the legacy paper files.
3. Better alert quality, with analysts spending their time on cases that matter.
4. Faster and better-quality reporting to FINTRAC through case management improvements.
5. Clean data lineage from source systems into monitoring.

Numeric targets are held in the confidential *Compliance Strategy FY2027*.

## Scope

In scope: scenario library redesign and migration; Undertow case management and reporting changes; Mariner KYC periodic review workflow; digitization and migration of legacy KYC files; data feeds from Tidewater, Current and Ballast; training. Out of scope: sanctions screening on Breakwater, which Payments owns; digital identity verification on Verity, other than interface changes; and the Real-Time Rail's own controls.

## Milestones

| Milestone | Planned |
|---|---|
| Mobilization and design | Q1 FY2026 |
| Design decisions endorsed by the AML/ATF Oversight Committee | May 2026 |
| Case management and reporting changes in test | Q1 FY2027 |
| Scenario library built; parallel running begins | Q1 to Q2 FY2027 |
| Decision gate to retire the legacy library | March 2027 |
| Legacy library decommissioned | Q3 FY2027 |

Schedule status and spend are reported in the confidential *AML Transformation: Steering Committee Status Report*.

## Governance

The Chief Compliance Officer chairs the steering committee. The Chief Anti-Money Laundering Officer is the sponsor. Members include the Head of Anti-Money Laundering and Anti-Terrorist Financing, the Head of Financial Intelligence Unit, the Chief Operating and Technology Officer's delegate, the Chief Financial Officer's delegate and the Chief Risk Officer's delegate. The programme director reports monthly to the AML/ATF Oversight Committee and the Technology and Cyber Risk Committee when platform risk is involved.

## Dependencies

- Technology releases from the Undertow vendor and from Application Engineering.
- Data feeds from Tidewater, Current and Ballast owned by Retail, Payments and Wealth.
- Wealth and Retail operations for file digitization.
- The Architecture Review Board for design approval.

## Risks

| Risk | Mitigation |
|---|---|
| Data quality of legacy files delays migration | Deferral window approved by the committee; data cleansing sprints |
| Parallel running overloads analysts | Contract capacity plan; phased cut-over by product |
| Vendor release timing | Joint plan and escalation path |
| Regulatory examination while systems change | Evidence packs and clear change communications |
