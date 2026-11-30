---
title: "New EFT Originator Onboarding Procedure"
id: payments-eft-and-clearing-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of EFT and Clearing"
version: "1.5"
effective: 2026-05-15
review: 2027-05-15
summary: "How EFT Client Onboarding approves a business client to originate pre-authorized debits and direct deposit credits."
systems: [portside, acss-gateway, current, beacon, kyc-hub]
products: [eft]
related: [payments-eft-and-clearing-overview, eft-operating-guide, payments-risk-policy, payments-operating-model]
---

# New EFT Originator Onboarding Procedure

## Purpose

This procedure describes how the EFT and Clearing unit approves a business client as an EFT originator, sets its limits and takes it into production. An originator that sends pre-authorized debits can create returns, disputes and fraud losses, so approval needs a risk review before the first file is accepted.

## Roles

- **Relationship manager:** sponsors the client and supplies business information.
- **EFT Client Onboarding analyst:** runs the checklist and configures the client.
- **EFT Products lead:** reviews exceptions to standard terms.
- **Fraud Operations analyst:** reviews the business model and expected return behaviour.
- **Head of EFT and Clearing:** approves originators that do not meet standard criteria.

## Steps

1. **Request.** The relationship manager submits an originator request in Portside with the client's business description, expected volumes, file formats and the kind of authorizations it collects from payers.
2. **Know your client.** Confirm that client due diligence in Mariner KYC is complete and current under the *Know Your Client Standard*. A client with an overdue review cannot proceed.
3. **Business review.** The analyst checks the business model. Higher-risk models, such as subscription services, online gaming, debt collection and payday-style lenders, go to Fraud Operations for review.
4. **Authorization evidence.** The client must show how it collects and stores payer authorizations. Payers' authorizations must be available on request.
5. **Limits.** The analyst proposes file and daily limits using the parameters in *Electronic funds transfer (EFT): Pricing and Risk Parameters*. New originators start at reduced limits.
6. **Technical set-up.** Configure the file format, control totals and encryption keys in Current and ACSS Gateway. Complete a test file in the test environment.
7. **Approval.** A second analyst checks the checklist and the Head of EFT and Clearing approves any exception.
8. **Go live.** Release the client to production with the first files held for a manual review by Payments Operations.
9. **Early monitoring.** For the first three months, Fraud Operations reviews return rates and unusual patterns weekly.

## Controls and records

- No one may configure and approve the same client.
- The onboarding record keeps the checklist, risk review, approvals and evidence, and is retained under the group retention schedule.
- Exceptions to the standard terms are reported to the Payments Risk Committee in the monthly risk report.
- An originator that fails to remediate high return rates is suspended under the parameters document.
