---
title: "Trade Finance Automation: Programme Charter"
id: trade-finance-automation-charter
division: commercial
classification: internal
doc_type: programme-charter
owner: "Group Head, Business and Commercial Banking"
version: "1.2"
effective: 2026-09-10
review: 2027-09-11
summary: "Why Trade Finance Automation exists, its scope, milestones, governance, dependencies and risks."
systems: [tradewind, breakwater, swift-gateway, fathom, current]
policies: [change-mgmt-standard, ai-use-policy, aml-atf-policy]
refers_to: [trade-finance-automation-status-report]
related: [trade-finance-automation-status-report, commercial-strategy-fy2027, commercial-trade-finance-overview, commercial-trade-finance-procedure]
---

# Trade Finance Automation: Programme Charter

## Background and problem

Trade Finance staff examine documents by hand, key data into Tradewind and screen parties and goods through several steps. Processing is slow, error-prone and hard to scale, and financial crime teams want better evidence of screening and trade-based money laundering checks.

## Objectives

1. Extract data from trade documents automatically and populate Tradewind.
2. Automate sanctions and trade-based money laundering screening through Breakwater with clear alert handling.
3. Streamline issuance, amendment and examination workflows with maker-checker controls.
4. Improve client visibility into the status of their instruments.

## Scope

**In scope**

- Document imaging and extraction in Tradewind
- Screening integration with Breakwater and the SWIFT Gateway
- Workflow redesign for issuance, amendments and examination
- Training for Trade Operations and document examiners

**Out of scope**

- Capital Markets trade products and foreign exchange
- Changes to credit adjudication for trade lines
- Changes to payments rails

## Milestones

| Milestone | Target date |
|---|---|
| Document extraction proof of concept | July 2026 |
| Workflow and imaging build | December 2026 |
| Automated screening | March 2027 |
| Go-live | May 2027 |

Dates are planning dates and are reported against in the steering committee status report, *Trade Finance Automation: Steering Committee Status Report*, which is confidential.

## Governance

- **Sponsor:** Group Head, Business and Commercial Banking.
- **Programme director:** appointed from Business and Commercial Banking, with a technology lead from Application Engineering.
- **Steering committee:** meets monthly; approves scope, budget, schedule and phase gates.
- **Architecture Review Board:** approves the target architecture and integration design.
- **Change Advisory Board:** approves production releases under the Technology Change Management Standard.
- **New Product Approval Committee:** informed of changes that alter client-facing products under the New Product and Initiative Approval Policy.

## Dependencies

- Breakwater and Sanctions Screening Operations in Juniper Bay Payments
- Vendor release of Tradewind imaging features
- Records retention rules for trade documents
- Model Risk Management review for extraction models under the Responsible AI Policy

## Risks

- Extraction accuracy on poor-quality scans.
- Examiner adoption and training.
- Screening changes dependent on shared payments change windows.

## Success measures

- Reduction in manual keying
- Faster examination turnaround
- Fewer discrepancies missed
- Clean audit results for sanctions screening evidence

## Approval

This charter was approved by the steering committee and the Chief Operating and Technology Officer. Changes to scope or objectives need steering committee approval and a charter revision.
