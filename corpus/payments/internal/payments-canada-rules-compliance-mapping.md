---
title: "Meeting Payments Canada by-laws and rules (Lynx, ACSS, Real-Time Rail): Compliance Mapping"
id: payments-canada-rules-compliance-mapping
division: payments
classification: internal
doc_type: regulatory-mapping
owner: "President, Juniper Bay Payments"
version: "1.3"
effective: 2026-07-01
review: 2027-07-01
summary: "How Juniper Bay Payments meets the Payments Canada by-laws and rules for Lynx, ACSS and the Real-Time Rail, by requirement, owner, control, evidence and known gap."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, image-clearing, treasury-ops]
policies: [payments-risk-policy, cryptography-standard, bcm-standard]
related: [payments-risk-policy, rpaa-compliance-mapping, payments-incident-review-01, payments-incident-review-02, payments-eft-and-clearing-overview]
---

# Meeting Payments Canada by-laws and rules (Lynx, ACSS, Real-Time Rail): Compliance Mapping

## Purpose

This mapping shows how Juniper Bay Payments, working through Juniper Bay Bank as a direct participant, meets the by-laws and rules of Payments Canada for Lynx, the Automated Clearing Settlement System (ACSS) and the Real-Time Rail. It restates the requirements in plain terms and does not quote them. The Head of Sanctions and Payments Compliance interprets the rules with Legal; the Head of Payments Operations is the day-to-day owner of participation.

## Requirements, owners and controls

| Requirement in plain terms | Owner | Control, process or system | Evidence |
|---|---|---|---|
| Meet technical and security conditions for connecting to each system | Head of Payments Technology | Lynx Gateway, ACSS Gateway, RTR Gateway; certificate and key management under the *Cryptography and Key Management Standard* | Connectivity certificates; annual technical attestation |
| Use the required message standards (ISO 20022) | Head of Wires and High-Value Payments | Current native ISO 20022; migration programme | Message conformance tests |
| Settle obligations on time and hold the liquidity needed | Group Treasurer | Sounding Line settlement position monitoring | Settlement reports |
| Operate within the time windows of each system | Head of Payments Operations | Cut-off controls; queue monitoring | Daily operations log |
| Process and return items within the rules, including PAD returns and disputes | Head of EFT and Clearing | Returns and Disputes team; ACSS Gateway | Return statistics; dispute files |
| Apply rules on pre-authorized debits: payer authorization and originator conduct | Head of EFT and Clearing | *New EFT Originator Onboarding Procedure* | Onboarding files |
| Maintain operational resilience and tell the operator of incidents | Head of Payments Operations | *Payment Incident Runbook*; failover tests | Incident records and test reports |
| Support fraud and mistaken-payment handling for real-time payments | Head of Fraud Operations | *Real-Time Rail Mistaken Payment Return Request Procedure* | Case records |
| Complete the annual self-assessment and cooperate with audits | Head of Sanctions and Payments Compliance | Annual self-assessment | Submitted assessment |

## Evidence and testing

Each control is tested once a year by the first line and by the second line on a sample. Internal Audit reviews the participation programme every two years. Evidence is stored in Bulwark and kept under the group retention schedule.

## Known gaps and remediation

The 2026 self-assessment found two minor gaps. Related incident reviews identified further control weaknesses:

| Gap | Source | Owner | Remediation date |
|---|---|---|---|
| Not every gateway certificate was in the managed certificate inventory | Lynx Gateway incident review | Head of Payments Technology | 2026-03-31 |
| Duplicate file check in the ACSS Gateway relied only on file reference | EFT duplicate file incident review | Head of EFT and Clearing | 2026-06-30 |
| Network changes were not checked against the Real-Time Rail dependency | Real-Time Rail connectivity incident review | Head of Real-Time Payments | 2026-09-30 |
| Evidence of annual failover test for the cheque image exchange was incomplete | Self-assessment | Head of EFT and Clearing | 2026-11-30 |
| Process step for notifying Payments Canada of a participant incident was not in the runbook in full | Self-assessment | Head of Payments Operations | 2026-12-15 |

## Governance

The Payments Risk Committee reviews the mapping twice a year and tracks gap closure. The Head of Payments Operations reports changes to Payments Canada rules, which are assessed by Compliance.
