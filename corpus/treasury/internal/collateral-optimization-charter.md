---
title: "Collateral Optimization: Programme Charter"
id: collateral-optimization-charter
division: treasury
classification: internal
doc_type: programme-charter
owner: "Group Treasurer"
version: "1.1"
effective: 2026-01-15
review: 2027-01-15
summary: "Programme charter for allocating collateral to the cheapest and most capital-efficient use across the group."
systems: [collateral-mgmt, keystone-alm, treasury-ops, sextant]
policies: [liquidity-risk-policy, capital-management-policy]
refers_to: [collateral-optimization-status-report]
related: [treasury-treasury-operations-overview, treasury-liquidity-management-overview, capital-management-policy, collateral-optimization-status-report, capital-markets-capital-markets-middle-office-overview]
---

# Collateral Optimization: Programme Charter

## Problem

Collateral at Juniper Bay is held and allocated by several teams: Treasury Operations for central bank and clearing house needs, Capital Markets for securities financing and derivatives margin, and Business and Commercial Banking for secured lending. Each allocates to its own need, which can leave eligible collateral unused where it would lower funding costs or free capital.

## Objectives

1. Give Corporate Treasury a single view of eligible collateral across the group.
2. Allocate collateral to the lowest-cost eligible funding or margin use, within limits and policy.
3. Reduce the funding cost and risk-weighted assets associated with collateral.
4. Reduce manual collateral movements.

## Scope

In scope: collateral inventory and eligibility rules; an allocation engine integrated with Margin Call and Keystone; reporting for Treasury and Capital Markets; commercial collateral data from Sextant where it is used in funding. Out of scope: client collateral held by Custody Hub and the credit decision on collateral for loans.

## Phases

1. Business case and design, approved by ALCO.
2. Pilot using Margin Call data.
3. Automated allocation engine.
4. Extension to securities financing in Capital Markets.

## Governance

Sponsor: Group Treasurer. Programme lead: Head of Treasury Operations with the Head of Liquidity Management. The steering committee includes the Group Head, Capital Markets or a delegate, a delegate of the Chief Risk Officer and a Finance representative. See *Collateral Optimization: Steering Committee Status Report*.

## Dependencies

Margin Call data quality, eligibility tables from central bank and clearing houses, Risk Management's review of eligibility rules, and Keystone integration.

## Risks

- Eligibility rules change often and must be refreshed.
- Capital Markets desks may disagree on allocation priority.
- Collateral records in source systems have gaps that must be corrected.
- Allocation errors could cause operational loss; controls and limits are built in.
