---
title: "Supplier Invoice Processing and Payment Run"
id: sop-supplier-payment-run
division: finance
classification: internal
doc_type: sop
owner: "Head of Procurement"
version: "4.3"
effective: 2026-07-06
review: 2027-07-06
summary: "How supplier invoices are matched to purchase orders and receipts, how exceptions are resolved, how the payment run is approved and how supplier bank detail changes are verified."
systems: [procure, anchor]
policies: [procurement-policy, signing-authorities]
related: [procurement-policy, finance-procurement-and-strategic-sourcing-procedure, procure-system-overview, signing-authorities, sop-third-party-onboarding]
---

# Supplier Invoice Processing and Payment Run

## Purpose

This procedure makes sure the bank pays only for goods and services it ordered and received, pays the right supplier the right amount on time, and does not send money to a fraudster who has changed a supplier's bank details.

## Scope

All invoices for goods and services received through Provisioner and paid from Anchor, in Canadian and foreign currencies. Payments to clients, employee expenses, taxes and payroll are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Accounts payable clerk | Captures and matches invoices |
| Requester | Confirms receipt of goods or services in Provisioner |
| Accounts payable supervisor | Resolves exceptions and prepares the payment proposal |
| Vendor master data analyst | Maintains supplier records and bank details |
| Payment approver | Authorizes the payment run under the signing authorities |
| Head of Procurement | Owns the process |

## Trigger and frequency

Invoices are processed as they arrive, usually within two business days of receipt. The payment run is scheduled twice a week, and an urgent payment can be made out of cycle with extra approval.

## Procedure

1. The accounts payable clerk receives the invoice by the electronic channel or mail, and Provisioner captures the key fields: supplier, invoice number, date, amount, tax and purchase order reference.
2. Provisioner checks the invoice against duplicates by supplier, number and amount, and rejects probable duplicates for a clerk's decision.
3. Provisioner performs a three-way match of the invoice to the purchase order and to the goods receipt or service confirmation, on quantity, price and tax within the tolerance in the *Procurement Policy*.
4. An invoice that matches within tolerance is approved for payment automatically. The clerk checks any posted tax coding in Anchor.
5. If the invoice does not match, the system routes it to the supervisor, who identifies the reason: missing receipt, price variance, over-delivery, unordered item or coding error.
6. The clerk contacts the requester to confirm receipt, or the buyer to correct the purchase order, or the supplier to get a credit note. Exceptions are tracked in Provisioner.
7. Invoices without a purchase order are accepted only for categories exempt in the policy, and need approval by the budget owner according to the signing authorities.
8. On the payment run day, the supervisor generates the payment proposal in Anchor, selecting invoices due for payment under terms. Discounts for early payment are considered according to the policy.
9. The supervisor checks the proposal for unusual items, large amounts, new suppliers and first payments after a bank detail change, and removes or holds anything that looks wrong.
10. The payment approver reviews the proposal summary and approves according to its total and the largest single payment. Two approvers are required where the policy sets out.
11. Anchor releases the payment file to the bank's payment system, and the supervisor reconciles the file total to the proposal.
12. Supplier bank detail changes are handled only by the vendor master data analyst. The analyst verifies the request by calling the supplier on a number already held in the supplier record, not one from the request, and records the call. A second analyst approves the change.
13. The first payment after a change is held until it has been checked again by the supervisor.
14. The supervisor reviews returned or rejected payments, corrects the supplier data and notifies the requester.

## Controls

- Duplicate and match checks automated in Provisioner.
- Segregation of duties among vendor master, invoice entry and payment approval.
- Callback verification for every bank detail change.
- Monthly review of vendor master changes by Procurement and Finance.

## Exceptions and escalation

An invoice on hold beyond the terms is reported to the budget owner and the Head of Procurement. A suspected fake invoice or changed bank detail fraud is reported at once to Corporate Security and Investigations, and the payment is recalled where possible. Urgent payments need approval from the Chief Financial Officer's delegate, within the *Signing and Approval Authorities Policy* limits.

## Records

Invoices, matches, approvals and callback records are retained under the *Records Management and Retention Policy* and tax rules.

## Service levels and measures

Invoices processed within two business days; touchless match rate; payments on time; bank detail changes verified by callback.

## Related documents

*Procurement Policy*; *Signing and Approval Authorities Policy*; *Third-Party Risk Onboarding and Due Diligence*; *Provisioner System Overview*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 4.2 | 2026-01-12 | Callback on bank detail changes strengthened | Head of Procurement |
| 4.3 | 2026-07-06 | First payment hold after a change | Chief Financial Officer |
