---
title: "Provisioner System Overview"
id: procure-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-04-06
review: 2027-04-06
summary: "What Provisioner, the procure-to-pay system, does, how it is hosted and what it connects to."
systems: [procure, anchor, vendor-risk, legal-matters]
policies: [procurement-policy, third-party-risk-policy, signing-authorities, cloud-standard]
related: [vendor-risk-system-overview, anchor-system-overview, legal-matters-system-overview, procurement-policy, third-party-risk-policy]
---

# Provisioner System Overview

## Purpose

Provisioner is the procure-to-pay system for Juniper Bay. It supports sourcing events (requests for proposal and quotation), supplier onboarding, contract records and renewals, purchase requisitions and orders, goods and service receipts, and supplier invoices through to payment. It enforces the approval routes in the *Procurement Policy* and the *Signing and Approval Authorities Policy*, so a purchase over a delegated authority cannot be ordered without the right approver. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner |
| Head of Procurement and Strategic Sourcing | Process owner; supplier catalogue and sourcing rules |
| Head of Third-Party Risk Management | Supplier due diligence requirements |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Budget holders and requesters across all divisions, Procurement category managers, Accounts Payable in Finance, Legal for contract review and Third-Party Risk analysts. Roughly every employee with spending authority has an account, reached through Helm single sign-on.

## Architecture and hosting

Provisioner is a software-as-a-service application hosted by the vendor in Canada. Application Engineering configures workflows, approval matrices and catalogues; the vendor operates the platform. Approval matrices mirror the delegated authority schedule, which is maintained by Finance and held in the confidential signing authority documents, not in this overview.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Anchor | Out | Approved purchase orders and commitments in; invoice postings and payments to the ledger |
| Convoy | Both | New supplier requests trigger due diligence; criticality ratings flow back to control onboarding |
| Brief | Out | Legal contract records for outside counsel engagements |
| Helm | In | Single sign-on and approver hierarchy |

## Data

Provisioner holds supplier contact and banking details, contract terms and invoice data. Supplier banking changes are verified by call-back under the Accounts Payable procedure, which is the main fraud control. Data is classified under the *Data Classification and Handling Standard*, and records are kept under the *Records Management and Retention Policy*.

## Support and change

Releases follow the vendor's quarterly cycle, tested by Procurement before the Change Advisory Board approves configuration changes. Third-party oversight follows the *Third-Party Risk Management Policy*, and Provisioner itself is listed in Convoy.

## Resilience

Provisioner depends on the vendor's resilience arrangements, which Technology Resilience reviews annually; the commitments are recorded in the service agreement and in Lifeboat. As a tier 3 system it has no separate Juniper Bay disaster recovery plan. During an outage, urgent payments follow the manual Accounts Payable procedure.
