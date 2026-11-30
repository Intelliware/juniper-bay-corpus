---
title: "Mortgage Origination Modernization: Programme Charter"
id: mortgage-origination-modernization-charter
division: retail
classification: internal
doc_type: programme-charter
owner: "Group Head, Personal Banking"
version: "1.2"
effective: 2025-11-17
review: 2026-11-17
summary: "Charter for Mortgage Origination Modernization: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [bayline, pilot, sextant, lighthouse, mooring-servicing, bureau-gateway]
products: [fixed-mortgage, variable-mortgage, home-equity-line]
policies: [residential-mortgage-underwriting, change-mgmt-standard, third-party-risk-policy]
refers_to: [mortgage-origination-modernization-status-report]
related: [retail-mortgages-and-home-equity-overview, osfi-b20-compliance-mapping, bayline-system-overview, retail-operating-model, retail-strategy-fy2027]
---

# Mortgage Origination Modernization: Programme Charter

## Problem statement

Mortgage applications at Juniper Bay Bank pass through too many manual hand-offs between Bayline, the broker and branch channels, appraisal ordering and underwriting. Clients wait longer than they should for a decision and a commitment, underwriters spend time re-keying data, and rate holds are often extended because the file is not ready. Volumes peak in spring and in the renewal waves, which exposes the weakest hand-offs.

## Objectives

1. Cut the time from application to commitment for eligible applications by moving them through a straight-through workflow.
2. Reduce manual re-keying and rework through integration of Bayline with Pilot, Bureau Gateway and Sextant.
3. Keep underwriting consistent with the *Residential Mortgage Underwriting Policy* and the expectations summarised in *Meeting OSFI Guideline B-20 Residential Mortgage Underwriting Practices and Procedures: Compliance Mapping*.
4. Give brokers, branch advisors and clients real-time status on the file.
5. Prepare Mooring Servicing for higher renewal volumes.

## Scope

**In scope:** the Bayline application and decision workflow for new mortgage applications in the broker and branch channels; integration with Pilot, Bureau Gateway, Sextant and the appraisal ordering service; status notifications through Lighthouse; reporting.

**Out of scope in phase 1:** Juniper Home Equity Line origination (phase 2), commercial or multi-unit lending, changes to credit policy limits, and replacement of Mooring Servicing.

## Milestones

| Phase | Milestone |
|---|---|
| 1 | Design and requirements complete (spring 2026) |
| 2 | Bayline workflow build complete (summer 2026) |
| 3 | Pilot in a single broker channel (first quarter of FY2027) |
| 4 | National broker rollout, then branch channel (through FY2027) |
| 5 | Home Equity Line origination (FY2028 planning) |

Detailed dates, budget and status are in the *Mortgage Origination Modernization: Steering Committee Status Report*, which is confidential to Personal Banking.

## Governance

- **Sponsor:** Group Head, Personal Banking.
- **Programme lead:** Head of Mortgages and Home Equity.
- **Steering committee:** meets monthly. Members are the sponsor, the Head of Retail Credit Risk Strategy, the Head of Application Engineering (Technology), a Finance business partner and a Compliance representative.
- Architecture decisions go to the Architecture Review Board; releases follow the Change Advisory Board.
- Scope changes need steering committee approval and an update to this charter.

## Dependencies

- **Bayline** as the origination platform; the vendor roadmap for the application workflow.
- **Pilot** for credit decision support, **Bureau Gateway** for credit reports, **Sextant** for collateral records.
- **Mooring Servicing** for funding and servicing hand-off.
- **Lighthouse** for client and broker notifications.
- An external appraisal service, managed under the *Third-Party Risk Management Policy*.
- Technology Operations Centres capacity for testing environments.

## Risks

| Risk | Mitigation |
|---|---|
| Appraisal service interface changes | Contract change freeze, early integration tests |
| Rules in Bayline drift from policy | Retail Credit Risk Strategy reviews each rule change before release |
| Pilot competes for operations staff with the renewal wave | Joint resource plan with Mortgages and Home Equity operations |
| Regulatory expectations change | Monthly check against the compliance mapping |
| Test environment instability | Environment SLAs agreed with Technology |

## Success measures

Time to commitment, share of applications through the straight-through path, rework rate, client and broker satisfaction, and no increase in underwriting exceptions. Targets are held in the confidential *Personal Banking Strategy FY2027*.
