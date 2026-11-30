---
title: "Electronic funds transfer (EFT): Staff Operating Guide"
id: eft-operating-guide
division: payments
classification: internal
doc_type: product-guide
owner: "Head of EFT Products, Payments"
version: "2.4"
effective: 2026-03-01
review: 2027-03-01
summary: "Staff guide to setting up and servicing pre-authorized debits, direct deposit credits and same-day EFT files for business clients."
systems: [current, acss-gateway, portside, beacon, kyc-hub]
products: [eft]
refers_to: [eft-pricing-and-parameters]
related: [eft-pricing-and-parameters, payments-eft-and-clearing-overview, payments-eft-and-clearing-procedure, payments-canada-rules-compliance-mapping]
---

# Electronic funds transfer (EFT): Staff Operating Guide

## What the product is

Electronic funds transfer (EFT) lets a business client send credits, such as payroll or supplier payments, and collect debits, such as recurring payments from customers. Services are pre-authorized debits (PADs), direct deposit credits and same-day EFT files. Public fees are in the *Juniper Bay Payments Wire and EFT Fees and Cut-off Times* schedule; the next-day file cut-off is 6:00 p.m. ET and the same-day file cut-off is 11:00 a.m. ET.

## Eligibility checks

1. Business client with a payments account in good standing.
2. Client due diligence in Mariner KYC complete and current.
3. For PAD origination, a satisfactory business review and evidence that the client collects valid payer authorizations. This is done under the *New EFT Originator Onboarding Procedure*.
4. For credits only, confirmation of the funding account and signing authority.

PAD origination is not available to every business model. If the client sells subscriptions, collects debts or operates in a higher-risk sector, involve EFT Client Onboarding early.

## How to set up

1. Submit the originator request in Portside, with expected volumes and file formats.
2. EFT Client Onboarding sets limits and configures files. Limits, discounts and return-rate rules are in the confidential *Electronic funds transfer (EFT): Pricing and Risk Parameters*. Do not tell clients the monitoring triggers.
3. The client sends a test file and corrects errors.
4. Explain that new originators have lower limits at first and that early files may be reviewed before they are sent.

## Servicing

- **File status:** look up the file in Current. Statuses: received, validated, held, sent, settled.
- **Rejected files:** send the validation error report to the client. Common causes are bad control totals and wrong file layout.
- **Returned items:** returns are reported to the originator on the day they are received, with a return reason.
- **Payer disputes:** PAD disputes follow Payments Canada rules and are handled by Returns and Disputes.
- **Stop requests:** a client can ask us to stop a PAD file before it is sent; the request is logged.

## Common problems

| Problem | What to do |
|---|---|
| Client submitted the same file twice | Tell Payments Operations at once; do not resubmit |
| File after cut-off | Processed next window; no exceptions without the Head of EFT and Clearing |
| High returns | Refer to EFT Products and Fraud Operations |

## Escalation

Payments Operations shift lead for stuck files, Fraud Operations for suspected fraud or an originator that looks compromised, EFT Products for limits and discounts, Head of EFT and Clearing for exceptions.

## Systems

Portside, Current, ACSS Gateway, Beacon and Tidewater for postings.
