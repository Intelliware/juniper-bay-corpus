---
title: "New Merchant Onboarding and Risk Review Procedure"
id: payments-merchant-acquiring-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Merchant Acquiring"
version: "1.6"
effective: 2026-05-01
review: 2027-05-01
summary: "How Merchant Onboarding reviews a merchant application, assesses risk and activates a merchant account in Wharf."
systems: [acquirer-host, kyc-hub, breakwater, beacon, portside]
products: [merchant-services]
policies: [pci-standard, kyc-standard]
related: [payments-merchant-acquiring-overview, pci-dss-compliance-mapping, payments-fraud-operations-overview, pci-standard]
---

# New Merchant Onboarding and Risk Review Procedure

## Purpose

This procedure describes how Merchant Onboarding approves a business to accept card payments. The review protects the bank and the card networks from fraud, excessive chargebacks and illegal activity, and makes sure the merchant understands its cardholder data duties.

## Roles

- **Relationship manager or sales lead:** submits the application.
- **Merchant Onboarding analyst:** performs the review.
- **Merchant Risk analyst:** assesses business model and risk.
- **Head of Merchant Acquiring:** approves higher-risk merchants and exceptions.

## Steps

1. **Receive the application.** It includes legal name, business type, ownership, expected monthly volume and average ticket, and the type of sales: in store, online or by phone.
2. **Complete client due diligence.** Use Mariner KYC to identify the business and beneficial owners under the *Know Your Client Standard*. If the business is an existing client, confirm that the file is current.
3. **Screen.** Breakwater screens the business and its owners. Any alert follows the sanctions process; the merchant cannot be activated while an alert is open.
4. **Risk-tier the merchant.** Merchant Risk classifies the merchant as standard, elevated or high risk, using merchant category, delivery delays, subscription models, card-not-present share and history. High-risk categories go to the Head of Merchant Acquiring.
5. **Review the website or premises** for online merchants: terms, refund policy, delivery and product. Record screenshots.
6. **Set conditions.** Based on risk tier, decide settlement timing, a reserve if needed, a per-transaction ceiling and chargeback monitoring thresholds, using the product parameters.
7. **Contract.** The merchant signs the agreement, which includes cardholder data security obligations.
8. **Configure.** Create the merchant and terminals in Wharf and test a live transaction.
9. **Second check.** A second analyst verifies the file; the person who prepared it cannot activate it.
10. **Activate and monitor.** Activate in Wharf. Merchant Risk watches the first 90 days of activity for anomalies.

## Controls and records

- No merchant is activated with open sanctions or KYC items.
- The file keeps application, due diligence, risk-tier rationale, approvals and contract, retained under the group retention schedule.
- A monthly report of onboarded merchants by risk tier goes to the Head of Merchant Acquiring and the Payments Risk Committee.
- Cardholder data must never be collected on the application form.
