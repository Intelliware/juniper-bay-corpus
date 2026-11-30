---
title: "Import Letter of Credit Issuance and Document Examination Procedure"
id: commercial-trade-finance-procedure
division: commercial
classification: internal
doc_type: procedure
owner: "Head of Trade Finance"
version: "3.1"
effective: 2026-08-24
review: 2027-08-25
summary: "Step-by-step procedure: Import Letter of Credit Issuance and Document Examination Procedure."
systems: [tradewind, breakwater, swift-gateway, fathom, current]
products: [letters-of-credit]
policies: [aml-atf-policy, kyc-standard, credit-risk-policy]
refers_to: [letters-of-credit-pricing-and-parameters]
related: [commercial-trade-finance-overview, letters-of-credit-operating-guide, letters-of-credit-pricing-and-parameters, trade-finance-automation-charter]
---

# Import Letter of Credit Issuance and Document Examination Procedure

## Purpose

To issue import letters of credit accurately and examine presented documents consistently, so that payment is made only against compliant documents and sanctions and financial crime risks are controlled.

## Scope

Applies to commercial import letters of credit issued by Juniper Bay Bank through Tradewind.

## Roles

- Trade relationship manager: sponsors the transaction and the credit line
- Trade operations officer: drafts and issues the instrument
- Document examiner: examines documents against the terms
- Compliance analyst: reviews screening alerts

## Procedure

1. The applicant submits the application and the underlying contract or pro-forma invoice.
2. The relationship manager confirms facility availability in Fathom and any cash margin as in *Letters of Credit and Guarantees: Pricing and Risk Parameters*.
3. The operations officer enters the application in Tradewind and screens all parties, vessels, ports and goods through Breakwater.
4. The compliance analyst clears or escalates alerts; unresolved matters go to the Financial Intelligence Unit and the transaction is paused.
5. A second officer checks the draft against the application and approved wording; Tradewind issues the instrument through the SWIFT Gateway.
6. When documents are presented, the examiner checks them within the allowed time against the terms and records each discrepancy.
7. The applicant is notified of discrepancies and decides whether to waive; if so, payment is authorized by two officers.
8. Settlement is made through Current, the exposure is released in Fathom and the instrument is closed.

## Controls

- Maker-checker on issuance, amendment and payment
- Trade-based money laundering indicators, such as inconsistent pricing, are escalated
- No payment on documents with unresolved sanctions alerts
- Monthly quality review of examination decisions

## Records

Instrument, documents, screening results and decisions are retained in Tradewind, with the records retained as set by the Records Management and Retention Policy.

## Exceptions and escalation

Any step that cannot be completed as written is escalated to the Head of Trade Finance the same business day. Exceptions to policy are never approved by the person who requested them. Repeated exceptions of the same kind are reported in the quarterly business review and reviewed by the Commercial Credit Forum where they concern credit.
