---
title: "Merchant Onboarding and Risk Review"
id: sop-merchant-onboarding
division: payments
classification: internal
doc_type: sop
owner: "Head of Merchant Acquiring"
version: "2.1"
effective: 2026-03-23
review: 2027-03-23
summary: "How Merchant Acquiring risk-rates, underwrites, prices and activates a new merchant on Wharf, and how it monitors the merchant afterwards."
systems: [acquirer-host, kyc-hub]
policies: [payments-risk-policy, aml-atf-policy, pci-standard]
refers_to: [merchant-discount-rate, merchant-discount-rate-parameters]
related: [payments-merchant-acquiring-overview, pci-dss-compliance-mapping, payments-risk-policy, sop-card-dispute-chargeback, kyc-standard]
---

# Merchant Onboarding and Risk Review

## Purpose

A merchant who accepts cards through Juniper Bay becomes a credit and fraud exposure: if the merchant fails, closes or sells goods that are never delivered, Juniper Bay as acquirer pays the cardholder. This procedure explains how Merchant Acquiring decides whether to accept a merchant, on what terms, and how it watches the merchant after activation.

## Scope

New merchants, including those introduced by Juniper Bay business banking and by independent sales partners, for card-present and online acceptance. Changes to an existing merchant's business model follow the same steps from step 4.

## Roles

| Role | Responsibility |
|---|---|
| Merchant sales representative | Collects the application and the client's documents |
| Merchant onboarding analyst | Checks identity, business and category; prepares the file |
| Merchant underwriter | Rates risk, sets reserves and limits |
| Pricing desk | Confirms that proposed rates fall within delegated pricing authority |
| Terminal deployment coordinator | Orders and activates terminals |
| Head of Merchant Acquiring | Approves high-risk merchants and exceptions |

## Trigger and frequency

A merchant application, or an event on an existing merchant (change of owner, new product line, spike in disputes).

## Before you start

You need Wharf, access to Mariner KYC and the merchant category list kept by Merchant Acquiring. Check that the sales representative has the beneficial ownership and trading history for the application.

## Procedure

1. **Receive the application.** The representative submits the application in Wharf with identification, business registration, bank account details and expected volumes.
2. **Know the client.** The analyst runs identity, beneficial ownership and sanctions checks in Mariner KYC, and completes the due diligence the *Know Your Client Standard* requires. A failed check stops the file.
3. **Classify the category.** Assign the merchant category. Higher-risk categories, such as travel booked in advance, ticketing and subscriptions, need underwriter and Head of Merchant Acquiring approval.
4. **Underwrite.** The underwriter reviews financial statements, trading history, delivery times, refund policy, online presence and expected chargebacks. The risk rating and the exposure limit are entered in Wharf.
5. **Set reserves.** If the exposure from delayed delivery is material, the underwriter sets a rolling reserve or settlement delay, using the rules in *Payments Risk Policy*. Reserve amounts are kept in Wharf.
6. **Approve pricing.** The pricing desk confirms the proposed rate or margin sits within delegated authority under *Merchant Discount Rate and Pricing: Parameter Schedule*. Rates outside authority need the Head of Merchant Acquiring.
7. **Sign and activate.** The merchant signs the agreement. The coordinator orders terminals, configures them and activates the merchant in Wharf. Online merchants must confirm secure payment page compliance before go-live.
8. **Monitor.** After activation, Wharf reports volumes against expectation, refund rate, chargebacks and authorisation anomalies daily. Review the merchant at the interval set by its risk rating.

## Controls

Maker-checker between analyst and underwriter; no activation without a complete KYC record; reserves reviewed at every periodic review; independent quality assurance on a sample of onboarding files each quarter.

## Exceptions and escalation

Any merchant with a dispute ratio near the network monitoring level, any sudden growth in volume or any mismatch against the declared business goes to the underwriter within one business day and, if unresolved, to the Head of Merchant Acquiring, who may delay settlement or terminate the agreement.

## Records

Application, KYC file, risk rating, reserve decision and pricing approval are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Time from complete application to activation, share of files with exceptions, merchant losses, chargeback ratio by portfolio, overdue periodic reviews.

## Related documents

*Merchant Acquiring: Unit Overview*, *Meeting Payment Card Industry Data Security Standard (PCI DSS): Compliance Mapping*, *Card Dispute, Chargeback and Representment*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-10-27 | Reserve step added | Head of Merchant Acquiring |
| 2.1 | 2026-03-23 | Daily monitoring clarified | Head of Merchant Acquiring |
