---
title: "Funds Transfer Pricing: Operating Procedure"
id: treasury-funds-transfer-pricing-procedure
division: treasury
classification: internal
doc_type: procedure
owner: "Head of Funds Transfer Pricing"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "Quarterly curve build, approval, publication and dispute handling for funds transfer pricing."
systems: [keystone-alm, anchor, ledgerline, tributary]
policies: [ftp-policy, model-risk-policy]
related: [treasury-funds-transfer-pricing-overview, ftp-policy, alco-terms-of-reference, retail-quarterly-review-fy2026-q4, treasury-asset-liability-management-procedure]
---

# Funds Transfer Pricing: Operating Procedure

## Purpose and scope

This procedure covers the quarterly construction, approval and publication of FTP curves, intra-quarter changes and the dispute process. The curve values are confidential to Corporate Treasury and appear only in ALCO papers and minutes.

## Quarterly cycle

1. **Week 1: data.** Curve Construction collects base rate curves from ALM, market funding spreads from Wholesale Funding, deposit behaviour from Behavioural Modelling and liquidity buffer costs from Liquidity Management.
2. **Week 2: build.** Run the scripted curve build in Keystone. A second analyst reviews the output against the prior curve and explains any move beyond tolerance.
3. **Week 3: pre-read.** Circulate the proposal to Finance, the business-line finance partners and Liquidity and IRRBB Oversight.
4. **Week 4: approval.** The Head of FTP presents the proposed term liquidity premium curve to ALCO. ALCO decisions are minuted.
5. **Publish.** After approval, load the curves to Keystone, post them to Anchor and Ledgerline and notify the business-line finance partners within two business days.

## Intra-quarter changes

A change between quarters is limited to cases where a market event materially changes funding costs. It needs the Group Treasurer's approval and ALCO's ratification at the next meeting.

## Product overrides

Where a product needs a bespoke transfer rate (for example, a promotional term deposit or a fixed-rate mortgage campaign), the business-line finance partner submits a request with the expected volume and tenor. The Head of FTP approves or declines; the approval is recorded in the override register.

## Disputes

1. The business line raises a dispute in writing to the Head of FTP.
2. The unit acknowledges it within two business days and responds with analysis within the service level.
3. If unresolved, the Chief Financial Officer decides after hearing both parties.

## Controls and records

Four-eyes review of every curve and override, a log of changes, reconciliation of posted transfer rates to Keystone and retention of ALCO papers under the *Records Management and Retention Policy*.
