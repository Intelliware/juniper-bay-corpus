---
title: "Institutional Equities: Pricing and Risk Parameters"
id: equity-trading-pricing-and-parameters
division: capital-markets
classification: confidential:capital-markets
doc_type: pricing-parameters
owner: "Head of Global Markets Products, Capital Markets"
version: "1.2"
effective: 2026-05-18
review: 2027-05-18
summary: "Commission schedule, algorithm controls and order checks for Institutional Equities."
systems: [equities-oms, market-data-hub, meridian-risk, clearpoint]
products: [equity-trading]
policies: [trading-limits-policy]
related: [equity-trading-operating-guide, equity-trading-product-sheet, capital-markets-global-markets-equities-procedure, trading-limits-policy-limits-schedule]
---

# Institutional Equities: Pricing and Risk Parameters

## Purpose and scope

This document sets the commission schedule and pre-trade control parameters for Institutional Equities: cash equities, program trading and equity derivatives for institutional clients of Juniper Bay Securities Inc. and Juniper Bay Securities USA LLC. Orders flow through Spinnaker; positions are measured in Meridian. The *Institutional Equities: Staff Operating Guide* covers the process.

## Commission schedule

| Service | Standard rate |
|---|---|
| High-touch cash equities | 2.4 cents per share |
| Low-touch and direct market access | 0.9 cents per share |
| Program trading | 4.1 basis points of value |

Rates for large clients may be negotiated down to a floor set by Global Markets Products; the floor is 75 percent of the standard rate and requires the Head of Global Markets – Equities. Research-related commission allocation follows the *Equity and Fixed Income Research: Staff Operating Guide*.

## Pre-trade controls in Spinnaker

- Hard block on any single order above CAD 41 million in value.
- Price collar: an order priced more than 7.5 percent from the last price is rejected for review.
- Default algorithm participation cap of 18 percent of volume; a trader may raise it only with the desk head.
- Short sales require a locate recorded before the order is released.

## Equity derivatives

Approval from the Head of Global Markets – Equities is required for a single-name option position with delta above CAD 6.4 million. Vega and gamma are monitored against the *Trading Book Limits and Delegation Policy: Limits and Delegated Authorities Schedule*.

## Who may change these parameters

Commission rates are changed by the Head of Global Markets Products, Capital Markets. Pre-trade control values are changed through the Change Advisory Board with approval from the Head of Global Markets – Equities and Market Risk, because they are a key control against erroneous orders.
