---
title: "Funds Transfer Pricing: Unit Overview"
id: treasury-funds-transfer-pricing-overview
division: treasury
classification: internal
doc_type: unit-overview
owner: "Head of Funds Transfer Pricing"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "What Funds Transfer Pricing does, how it is organized and what it depends on."
systems: [keystone-alm, anchor, ledgerline, tributary]
policies: [ftp-policy]
related: [treasury-operating-model, treasury-funds-transfer-pricing-procedure, ftp-policy, alco-terms-of-reference, retail-overview]
---

# Funds Transfer Pricing: Unit Overview

## Role

Funds Transfer Pricing (FTP) is the internal pricing system that charges business lines for the funding they use and credits them for the funding they provide. It moves interest rate and liquidity risk from the business lines to Corporate Treasury and makes product profitability comparable. The rules are set in the *Funds Transfer Pricing Policy*, which ALCO approves.

## What the unit does

1. **Builds the FTP curves.** It combines the base interest rate curve, a term liquidity premium and, for some products, a behavioural adjustment into transfer rates by term and currency.
2. **Prices products.** It provides the transfer rate for each deposit, loan, mortgage and card product to Personal Banking, Business and Commercial Banking, Wealth Management and Capital Markets.
3. **Allocates liquidity costs.** It assigns the cost of holding liquid assets and contingent liquidity to the products that drive it.
4. **Runs the dispute process.** A business line can query a transfer rate or an allocation; the unit responds in line with its service levels.
5. **Reports.** The quarterly FTP review goes to ALCO with a proposal for the term liquidity premium curve. The actual curve levels are confidential to Treasury.

## Organization

The Head of Funds Transfer Pricing leads Curve Construction, Product Pricing and Profitability Reporting. The unit works with Financial Planning and Analysis for planning rates and with the Retail Pricing Committee on retail product pricing.

## Systems and data

Keystone calculates and stores the curves. Transfer rates are posted into Anchor and Ledgerline for management reporting. Product and balance data comes from Tributary.

## Governance

- ALCO approves the curve methodology and the quarterly term liquidity premium curve.
- Material methodology changes are reviewed by Model Risk Management when they depend on a statistical model.
- Internal Audit reviews the FTP process periodically.

## Controls

The curve is built by a scripted process in Keystone with four-eyes review. Any manual override needs the Head of FTP's written approval and is reported to ALCO. Business-line profitability reporting uses only approved curves.
