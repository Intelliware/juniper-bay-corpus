---
title: "Meeting Payment Card Industry Data Security Standard (PCI DSS): Compliance Mapping"
id: pci-dss-compliance-mapping
division: payments
classification: internal
doc_type: regulatory-mapping
owner: "President, Juniper Bay Payments"
version: "1.2"
effective: 2026-06-30
review: 2027-06-30
summary: "How Juniper Bay Payments meets the Payment Card Industry Data Security Standard (PCI DSS), by requirement area, owner, control, evidence and known gap."
systems: [switchyard, acquirer-host, cardinal, atm-fleet, beacon]
policies: [pci-standard, cryptography-standard, access-control-standard, vuln-mgmt-standard]
related: [pci-standard, payments-card-issuing-processing-overview, payments-merchant-acquiring-overview, payments-risk-committee-minutes-2026-05]
---

# Meeting Payment Card Industry Data Security Standard (PCI DSS): Compliance Mapping

## Purpose

This mapping shows how Juniper Bay Payments meets the Payment Card Industry Data Security Standard (PCI DSS) for the issuing and acquiring environments. It explains the requirement areas in plain terms and does not reproduce the standard. The President, Juniper Bay Payments is accountable; the Chief Information Security Officer owns the *Payment Card Data Security Standard*, which is the internal policy.

## Requirement areas, owners and controls

| Area in plain terms | Owner | Control, process or system | Evidence |
|---|---|---|---|
| Build and maintain secure networks and systems | Head of Payments Technology | Segmentation of the cardholder data environment; firewall rule reviews | Rule review records; network diagrams |
| Do not use vendor defaults; configure systems securely | Head of Payments Technology | Hardening standards; configuration checks on Switchyard and Wharf servers | Configuration scan results |
| Protect stored account data | Head of Card Issuing Processing | Data minimization; encryption and key management | Data discovery results; key custodian records |
| Protect account data in transit | Head of Payments Technology | Strong encryption on network links | Certificate inventory |
| Protect against malware | Chief Information Security Officer | Endpoint protection | Tool coverage reports |
| Develop and maintain secure systems and software | Head of Payments Technology | *Secure Software Development Standard*; patching | Code review and patch reports |
| Restrict access by business need to know | Head of Card Issuing Processing and Head of Merchant Acquiring | *Access Control Standard*; quarterly access reviews | Access review sign-offs |
| Identify and authenticate users | Chief Information Security Officer | Multi-factor authentication for administrators through Helm | Authentication reports |
| Restrict physical access | Head of Infrastructure and Cloud | Data centre access controls | Access logs |
| Log and monitor access | Security Operations Centre | Central logging and alerting | Log review records |
| Test security regularly | Chief Information Security Officer | Quarterly scans; annual penetration test | Scan and test reports |
| Maintain an information security policy and programme | Chief Information Security Officer | The standard; annual awareness training | Training records |

## Third-party service providers

Wharf is vendor-hosted. The Head of Merchant Acquiring obtains the vendor's compliance evidence each year and reviews it under the *Third-Party Risk Management Policy*. Merchants have their own obligations; Merchant Risk tracks their compliance.

## Assessment cycle

An external qualified assessor completes an annual assessment of the issuing and acquiring environments. Approved scanning vendors run quarterly external scans. The Head of Payments Technology reports results to the Payments Risk Committee and the Technology and Cyber Risk Committee.

## Known gaps and remediation

| Gap | Rating | Owner | Remediation date |
|---|---|---|---|
| Two low-rated findings from the annual assessment on log review evidence for a legacy server | Low | Head of Card Issuing Processing | 2026-07-31 |
| The late annual compliance report from the Wharf vendor | Medium | Head of Merchant Acquiring | 2026-10-15 |
| Merchant compliance tracking is incomplete for the smallest merchants | Medium | Head of Merchant Acquiring | 2027-03-31 |

## Governance

The Payments Risk Committee reviews this mapping twice a year and tracks gap closure.
