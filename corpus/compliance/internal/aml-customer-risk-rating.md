---
title: "AML Client Risk Rating"
id: aml-customer-risk-rating
division: compliance
classification: internal
doc_type: calculation-methodology
owner: "Chief Anti-Money Laundering Officer"
version: "4.1"
effective: 2026-06-01
review: 2027-06-01
summary: "How Mariner KYC scores the money laundering and terrorist financing risk of each client from weighted risk factors, which facts force a high rating, and how the rating sets the review cycle."
systems: [kyc-hub, undertow]
policies: [aml-atf-policy, kyc-standard]
refers_to: [aml-customer-risk-rating-parameters]
related: [sop-client-risk-rating-and-edd, kyc-standard, aml-atf-policy-limits-schedule, transaction-monitoring-scoring, kyc-hub-system-overview]
---

# AML Client Risk Rating

## Purpose and scope

This methodology explains how Juniper Bay rates the money laundering and terrorist financing risk of every client. It applies to individuals and entities onboarded by Juniper Bay Bank, Juniper Bay Wealth, Juniper Bay Payments and other entities that keep KYC records in Mariner KYC. The rating decides the level of due diligence, how often the client is reviewed and how closely Undertow monitors activity. The Chief Anti-Money Laundering Officer owns the method and relies on it for the enterprise risk assessment required by the *Enterprise AML/ATF and Sanctions Policy*.

## Formula

```text
Step 1  Factor points:   each factor f is assigned 0 (lower risk), 50 (medium) or 100 (higher risk) from its lookup table
Step 2  Weighted score:  Score = Σ over factors of ( weight_f × points_f ),      Σ weight_f = 1        (result 0 to 100)
Step 3  Band:            Low, Medium or High from the score bands
Step 4  Override:        Rating = High if any automatic trigger applies, whatever the score
Step 5  Review date:     Next review = last review + cycle for the final rating; sooner on a trigger event
```

The seven factors are geography (residence, citizenship, incorporation and transaction corridors), product and service, delivery channel, occupation or industry, client type and structure, politically exposed person or head of an international organization status (PEP and HIO), and adverse media. The lookup tables rank countries, products, channels and occupations; for example, a correspondent banking product, a non-face-to-face onboarding without strong verification, and a cash-intensive business each score at the high end of their factor.

Automatic high triggers: a foreign PEP or a family member or close associate of one; a domestic PEP or HIO; an existing suspicious transaction report on the client; a link to a jurisdiction covered by a ministerial directive; beneficial ownership that cannot be confirmed; confirmed credible adverse media about financial crime.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| points_f | Points for factor f | 0, 50 or 100 | Mariner KYC lookup tables |
| weight_f | Weight of factor f | Decimal | Methodology schedule |
| Score | Weighted score | 0 to 100 | Mariner KYC |
| Cycle | Review cycle for the rating | Months | KYC Standard |

## Conventions

- Scores are calculated at onboarding, at each periodic review, and when a trigger event changes a factor: a change of address or ownership, adverse media, a PEP determination, a transfer to a higher-risk product, or an alert outcome from Undertow.
- Each factor uses the worst applicable value: a client with accounts in two products takes the higher product points. Entities take the higher of the entity and its controlling owner's geography.
- Scores are rounded to one decimal; the band is applied to the rounded score.
- A relationship owner may propose a rating override with reasons. A downward override away from an automatic trigger is not permitted. Other overrides are approved by the AML Lead of the entity.
- Periodic review cycles are every three years for low risk, every two years for medium and every year for high, as set in the *Know Your Client Standard*. High-risk clients also receive enhanced due diligence and senior approval.
- The PEP determination for a new account is completed within 30 days of opening; the factor stays at the higher value until it is.

## Worked example

Illustrative values, not current parameters.

Illustrative weights: geography 0.20, product 0.15, channel 0.10, occupation 0.20, client type 0.15, PEP and HIO 0.10, adverse media 0.10. A small business client has medium geography (50), a high product (100), a low channel (0), a high occupation (100), medium client type (50), no PEP link (0) and no adverse media (0).

1. Score = 0.20 × 50 + 0.15 × 100 + 0.10 × 0 + 0.20 × 100 + 0.15 × 50 + 0 + 0 = 10 + 15 + 0 + 20 + 7.5 = 52.5.
2. With illustrative bands Low below 30, Medium 30 to below 65 and High 65 or more, the rating is Medium and the next review is in two years.
3. A second client has points 0, 50, 0, 50, 50, 0 and 0 and scores 25.0 (Low), but is the close associate of a foreign PEP. The automatic trigger forces the rating to High and the review cycle to one year, whatever the score.

## Parameters

The calibrated parameters are the factor weights, the score bands and the review cycle for each band beyond those in the standard. Current values are in the *AML Client Risk Rating: Parameter Schedule*. The score at which a client is rated high and triggers enhanced due diligence, the authority to retain or onboard a high-risk client, and the limits on deferring a review are in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Chief Anti-Money Laundering Officer owns the method and the AML/ATF Oversight Committee approves changes to weights and bands. Independent testing reviews the model design each year, and the two-year effectiveness review under the *Enterprise AML/ATF and Sanctions Policy* covers it. AML Quality Assurance samples closed reviews each month. The share of clients in each band, the override rate and the number of overdue reviews are reported to the committee. Changes are tested on a historical population and the migration between bands is reviewed before release.

## Regulatory basis

The Proceeds of Crime (Money Laundering) and Terrorist Financing Act and its regulations require a risk assessment, risk-based client identification, determination of PEP and HIO status, beneficial ownership confirmation of anyone owning or controlling 25% or more of an entity, ongoing monitoring and enhanced measures for higher risk. FINTRAC guidance describes the risk assessment expectations. This document is not legal or regulatory guidance.

## Related documents

*Client Risk Rating and Enhanced Due Diligence*, *Know Your Client Standard*, *Transaction Monitoring Scenarios and Alert Scoring*, *Mariner KYC System Overview*.
