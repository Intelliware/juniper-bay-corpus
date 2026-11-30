---
title: "Monthly FTP Curve Publication"
id: sop-ftp-curve-publication
division: treasury
classification: internal
doc_type: sop
owner: "Head of Funds Transfer Pricing"
version: "2.1"
effective: 2026-03-09
review: 2027-03-09
summary: "How the funds transfer pricing base curve and liquidity premium are built, reviewed and published to the businesses each month, and how FTP disputes are handled."
systems: [keystone-alm, anchor]
policies: [ftp-policy]
refers_to: [funds-transfer-pricing, funds-transfer-pricing-parameters]
related: [ftp-policy, treasury-funds-transfer-pricing-overview, alco-terms-of-reference, sop-irrbb-monthly-run]
---

# Monthly FTP Curve Publication

## Purpose

Funds transfer pricing (FTP) charges lending businesses for the funds they use and credits deposit businesses for the funds they raise, so that each business is measured on its own margin and Treasury carries the rate and liquidity risk. This procedure sets how the monthly FTP curves are built, checked and published, and how a business can challenge a rate it is charged.

## Scope

The monthly base curves for each currency and term, the liquidity premium by term, and the product-level rates that derive from them. The method is in *Funds Transfer Pricing Methodology*. The policy is *Funds Transfer Pricing Policy*.

## Roles

| Role | Responsibility |
|---|---|
| FTP analyst | Builds the curves and premium, prepares the package |
| FTP reviewer | Reviews the inputs and the results |
| Wholesale Funding representative | Confirms market funding costs |
| Head of Funds Transfer Pricing | Approves publication |
| Business finance partner | Receives the curves and raises disputes |
| ALCO | Receives the curves and the dispute report |

## Trigger and frequency

Monthly, in the first week of the month, for use from the first business day or the date set in the calendar. An interim update is allowed after a large market move with the Head of Funds Transfer Pricing's approval.

## Before you start

You need the month-end market curves from Keystone, the bank's recent term funding costs from Wholesale Funding, and the prior month's curves.

## Procedure

1. **Gather inputs.** The analyst extracts the market curves and the swap rates, and collects the term funding costs and issuance from Wholesale Funding.
2. **Build the base curve.** Construct the base curve for each currency by term, using the construction rules in *Funds Transfer Pricing Methodology*.
3. **Build the liquidity premium.** Add the liquidity premium by term, using the bank's funding spreads and the premium rules in the methodology. Calibrated values are kept in the parameter schedule.
4. **Check movements.** Compare the new curves with the prior month and with market moves. Large changes need a written explanation.
5. **Review.** The reviewer checks inputs, formulas and outputs, and the Wholesale Funding representative confirms that the premium reflects market conditions.
6. **Approve.** The Head of Funds Transfer Pricing approves. A change in methodology or parameters requires ALCO approval before use.
7. **Publish.** Load the curves into Keystone and send the FTP package to business finance partners, with the effective date. Anchor receives the FTP allocation rates for the month.
8. **Handle disputes.** A business that believes its rate is wrong sends a written dispute to the FTP team with the product, the rate charged and its reason. The analyst replies in the time in the policy; if the dispute is not settled, it goes to the Head of Funds Transfer Pricing and then to ALCO.

## Controls

Four-eyes on the build; changes of method only through ALCO; reconciliation of FTP allocations in Anchor to the totals; log of disputes reviewed quarterly.

## Exceptions and escalation

A late curve, a rate that cannot be calculated or a market dislocation is told to the Head of Funds Transfer Pricing, who decides whether to use the prior curve or issue an interim one. A dispute that would change a published rate retroactively needs the Chief Financial Officer's approval.

## Records

Inputs, curves, approvals, packages and disputes are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Curves published on the calendar date, curve corrections after publication, disputes answered on time, reconciliation differences in Anchor.

## Related documents

*Funds Transfer Pricing Policy*, *Funds Transfer Pricing: Unit Overview*, *Asset-Liability Committee (ALCO): Terms of Reference*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-08-11 | Dispute process added | Head of Funds Transfer Pricing |
| 2.1 | 2026-03-09 | Interim update rule added | Head of Funds Transfer Pricing |
