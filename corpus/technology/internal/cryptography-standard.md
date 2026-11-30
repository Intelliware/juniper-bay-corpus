---
title: "Cryptography and Key Management Standard"
id: "cryptography-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Information Security Officer"
version: "3.1"
effective: 2026-01-20
review: 2027-01-20
summary: "Requirements for encryption, key management and certificates, including the controls needed to meet PCI DSS."
policies: [cryptography-standard, info-security-policy, pci-standard]
related: [info-security-policy, technology-incident-review-01, technology-cyber-security-overview, osfi-b13-compliance-mapping]
---

# Cryptography and Key Management Standard

## Purpose and scope

This standard defines approved cryptographic algorithms, how keys and certificates are managed, and where encryption is mandatory. It supports OSFI Guideline B-13 and the cardholder-data requirements of PCI DSS, and applies to all systems that store or transmit Juniper Bay information.

## Roles

- **Cyber Security (Cryptography and PKI team):** owns approved algorithms, the enterprise certificate authority and the key management service.
- **System owners:** are responsible for registering certificates and keys for their systems and for renewals.
- **Hardware security module custodians:** hold dual control over the root keys.

## Requirements

1. **Approved algorithms.** Only algorithms on the approved list maintained by Cyber Security may be used. Proprietary algorithms are prohibited. The list is reviewed annually, including for future quantum-safe migration.
2. **Data in transit.** Confidential and restricted data is encrypted in transit between all networks zones, including inside the data centres. Weak protocol versions are disabled.
3. **Data at rest.** Confidential data is encrypted at rest in databases, files and backups. Cardholder data follows the *Payment Card Data Security Standard*.
4. **Key management.** Keys are generated in the key management service or a hardware security module, never in application code. Root and master keys use split knowledge and dual control. Keys are rotated on a schedule defined per key type and immediately after suspected compromise.
5. **Secrets.** Passwords, tokens and keys are stored in the secrets vault, not source repositories or configuration files. Shipwright scans for committed secrets.
6. **Certificates.** Every certificate is recorded in the central inventory with a team-owned mailbox for renewal alerts. Alerts fire well ahead of expiry and Lookout monitors tier 1 endpoints for impending expiry. Wildcard certificates require approval.
7. **Key destruction.** Keys and key material are destroyed securely at end of life, with a witnessed record for hardware security module keys.

## Exceptions

An exception requires the Chief Information Security Officer's approval and an expiry date; none is granted for the use of broken algorithms on systems handling cardholder data.

## Monitoring

Cyber Security reports certificate inventory completeness and upcoming expiries monthly. Post-incident learning from certificate near misses is built into this standard.

## Review

Annual, or on a cryptographic weakness affecting an approved algorithm.
