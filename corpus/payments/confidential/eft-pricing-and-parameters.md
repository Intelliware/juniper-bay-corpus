---
title: "Electronic funds transfer (EFT): Pricing and Risk Parameters"
id: eft-pricing-and-parameters
division: payments
classification: "confidential:payments"
doc_type: pricing-parameters
owner: "Head of EFT Products, Payments"
version: "2.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Price floors, discount authorities, originator limits, return-rate triggers and change authority for EFT services."
systems: [current, acss-gateway, portside, beacon]
products: [eft]
related: [eft-operating-guide, payments-eft-and-clearing-overview, payments-eft-and-clearing-procedure, payments-risk-policy-limits-schedule]
---

# Electronic funds transfer (EFT): Pricing and Risk Parameters

## Purpose

This document holds the confidential pricing and risk parameters for Electronic funds transfer (EFT): pre-authorized debits (PADs), direct deposit credits and same-day EFT files. Public fees are in the *Juniper Bay Payments Wire and EFT Fees and Cut-off Times* schedule. The *Electronic funds transfer (EFT): Staff Operating Guide* refers here for anything numeric about limits and discounts.

## Price floors and discounts

| Service | Floor price (CAD) |
|---|---|
| Pre-authorized debit, per item | 0.21 |
| Direct deposit credit, per item | 0.17 |
| Same-day EFT surcharge, per file | 6.00 |

A relationship manager may discount EFT fees by up to 30 percent. The Head of EFT Products, Payments may go up to 55 percent, never below the floors. Pricing exceptions are recorded in Portside.

## Originator limits

| Parameter | Value |
|---|---|
| Standard maximum value of a single EFT file | CAD 2,400,000 |
| Standard maximum debit value per day | CAD 4,100,000 |
| Limits in the first 90 days of a new originator | 40 percent of approved limits |

New originators are limited so that a fraudulent or unprepared client cannot generate large returns before the first return cycle has been seen.

## Return-rate triggers

Fraud Operations and EFT and Clearing monitor each originator's monthly PAD return rate.

| Trigger | Action |
|---|---|
| Return rate above 1.5 percent | Account review by the Head of EFT Products and the relationship manager |
| Return rate above 2.5 percent | Suspension of PAD origination until a remediation plan is approved |

## Settlement reserve

An originator with a weak financial profile or a history of returns may be required to hold a reserve of 8 percent of its average weekly debit value. The reserve is held in a restricted account.

## Changes

The Head of EFT Products owns these parameters with concurrence from the Chief Financial Officer, Juniper Bay Payments for prices, and the Chief Risk Officer for limits and reserve rules. Changes are reported to the Payments Risk Committee. The annual review happens in February.
