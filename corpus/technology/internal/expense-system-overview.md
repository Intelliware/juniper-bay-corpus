---
title: "Tally System Overview"
id: expense-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.5"
effective: 2026-03-23
review: 2027-03-23
summary: "What Tally, the expense claim and corporate card reconciliation system, does, how it is hosted and what it connects to."
systems: [expense, anchor, crewlist]
policies: [expense-policy, cloud-standard, data-classification, signing-authorities]
related: [anchor-system-overview, crewlist-system-overview, expense-policy, payroll-system-overview, procure-system-overview]
---

# Tally System Overview

## Purpose

Tally is where employees submit expense claims and where corporate card transactions are reconciled to receipts. It lets staff photograph receipts from the mobile app, build a claim, route it to their manager and have it paid through payroll or accounts payable. It applies the rules in the *Travel and Expense Policy*: eligible categories, per-diem rates, receipt rules and pre-approval for travel. It is a **resilience tier 4** system, the lowest tier, because a delay of several days does not harm clients or the bank's financial reporting.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner |
| Head of Financial Planning and Analysis | Policy owner for expense categories |
| Controller | Reviews exceptions and sampling results |
| Head of Application Engineering | Technology owner |

## Users

All employees who incur business expenses, their managers as approvers and delegates, and Finance staff who audit claims. Corporate card holders reconcile monthly. Access is through Helm single sign-on, and the approver hierarchy comes from Crewlist.

## Architecture and hosting

Tally is a software-as-a-service application hosted by the vendor in Canada, with a mobile app for receipt capture. Application Engineering configures categories, rules and approval workflows. Receipts are scanned with optical character recognition, which pre-fills the claim; the employee remains responsible for accuracy. The system flags duplicate claims, out-of-policy spending and weekend or unusual-merchant patterns for Finance review.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Anchor | Out | Expense postings by cost centre and account; card settlement entries |
| Crewlist | In | Employee records, cost centres and managers |
| Corporate card programme | In | Card transaction feed |

Reimbursements are paid in the payroll cycle or by accounts payable; Tally sends the payment file and does not hold bank details beyond the minimum the vendor needs.

## Data

Tally holds personal information about employees and details of business purposes, including client entertainment. Client names are not to be entered in free text where a client code exists. Data is classified under the *Data Classification and Handling Standard* and retained for the period set in the *Records Management and Retention Policy*.

## Support and change

Releases follow the vendor's schedule and are tested by Finance Operations. Questions go through Deckhand. The vendor is recorded in Convoy under the *Third-Party Risk Management Policy*.

## Resilience

Tally relies on the vendor's resilience arrangements, reviewed annually by Technology Resilience. It has no separate Juniper Bay disaster recovery plan; claims are queued and processed when service returns.
