---
title: "Payment Card Data Security Standard"
id: pci-standard
division: payments
classification: internal
doc_type: policy
owner: "Chief Information Security Officer"
version: "3.2"
effective: 2026-02-01
review: 2027-02-01
summary: "Group standard for protecting cardholder data in line with the Payment Card Industry Data Security Standard: scope, roles, requirements, exceptions and review."
systems: [switchyard, acquirer-host, cardinal, atm-fleet]
policies: [pci-standard, cryptography-standard, access-control-standard]
related: [pci-dss-compliance-mapping, payments-card-issuing-processing-overview, payments-merchant-acquiring-overview, payments-operating-model]
---

# Payment Card Data Security Standard

## Purpose

This standard sets how Juniper Bay Financial Group protects payment card data that it stores, processes or transmits. It supports the group's obligation to comply with the Payment Card Industry Data Security Standard (PCI DSS) and protects clients and merchants from card fraud. Compliance requirements are described in plain terms here and in *Meeting Payment Card Industry Data Security Standard (PCI DSS): Compliance Mapping*; this document is not a copy of the external standard.

## Scope

The standard applies to every system, network, process and person that stores, processes or transmits cardholder data or can affect its security. In scope: Switchyard, Cardinal, Wharf, Shoreline ATM software, card production interfaces, supporting databases, key management and the people who administer them. It also applies to third parties handling card data on the group's behalf.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Chief Information Security Officer | Approves this standard and reports compliance to the Technology and Cyber Risk Committee |
| President, Juniper Bay Payments | Accountable for compliance of the payments environment |
| Head of Card Issuing Processing | Owns the issuing cardholder data environment |
| Head of Merchant Acquiring | Owns the acquiring environment and merchant compliance programme |
| Head of Payments Technology | Maintains technical controls and evidence |
| Security Operations Centre | Monitors the cardholder data environment |
| Internal Audit | Provides independent assurance |

## Requirements

1. **Minimize card data.** Do not store card data unless there is a business need; never store security codes after authorization; mask card numbers when displayed.
2. **Segment the environment.** Systems that handle card data sit in defined network segments with controlled access.
3. **Protect stored data.** Encrypt stored card numbers and manage keys under the *Cryptography and Key Management Standard*.
4. **Protect data in transit** over open or public networks with strong encryption.
5. **Control access.** Grant access on a need-to-know basis and require multi-factor authentication for administrative access, following the *Access Control Standard*.
6. **Patch and scan.** Apply security patches and perform vulnerability scans, penetration tests and secure code reviews under the *Vulnerability Management Standard*.
7. **Log and monitor.** Record access to cardholder data and review logs.
8. **Third parties.** Obtain annual evidence of compliance from service providers that touch card data.
9. **Test.** Complete an annual assessment by a qualified assessor and quarterly scans by an approved vendor.

## Exceptions

An exception to a requirement needs a documented business reason and compensating controls, the approval of the Chief Information Security Officer and the President, Juniper Bay Payments, and a fixed expiry. Exceptions are reported to the Technology and Cyber Risk Committee.

## Monitoring and reporting

The Head of Payments Technology reports compliance status quarterly to the Payments Risk Committee, including open findings, scan results and third-party evidence. Breaches of cardholder data are managed as security incidents under the *Technology and Cyber Incident Management Standard*.

## Review

The standard is reviewed each year or when the external requirements change.
