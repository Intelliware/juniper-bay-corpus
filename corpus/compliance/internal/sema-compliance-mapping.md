---
title: "Meeting Special Economic Measures Act and Canadian sanctions regulations: Compliance Mapping"
id: sema-compliance-mapping
division: compliance
classification: internal
doc_type: regulatory-mapping
owner: "Chief Compliance Officer"
version: "1.8"
effective: 2026-06-08
review: 2027-06-08
summary: "How Juniper Bay meets the Special Economic Measures Act and Canadian sanctions regulations, by requirement, owner, control and evidence, with known gaps."
systems: [breakwater, undertow, current, tradewind, kyc-hub]
policies: [aml-atf-policy]
related: [aml-atf-policy, payments-sanctions-screening-operations-overview, pcmltfa-compliance-mapping, compliance-anti-money-laundering-and-anti-terrorist-financing-overview]
---

# Meeting Special Economic Measures Act and Canadian sanctions regulations: Compliance Mapping

## Purpose and basis

This document records how Juniper Bay meets the Special Economic Measures Act and the Canadian sanctions regulations made under it and related statutes. In plain terms, these laws prohibit dealing in property of listed persons and restrict specified activities and transactions with named countries, and they require financial institutions to disclose property they hold or control for listed persons. Compliance maintains the mapping; Payments operates screening. It is not legal advice, and screening scores and thresholds belong to the Payments confidential tuning documents.

## Mapping

| Requirement in plain terms | Owner | Policy, process and system | Evidence |
|---|---|---|---|
| Do not deal with listed persons or their property | All staff; Head of Sanctions and Payments Compliance | *Enterprise AML/ATF and Sanctions Policy* | Policy attestations |
| Screen clients at onboarding and when lists change | Head of Sanctions and Payments Compliance | Breakwater client screening fed by Mariner KYC and Lighthouse | Screening logs |
| Screen payments and parties to trade before release | Head of Sanctions Screening Operations | Breakwater on Current; trade items from Tradewind | Alert queues; hold records |
| Keep sanctions lists current | Sanctions Screening Operations | List management in Breakwater, updated on the day lists change | List update log |
| Resolve alerts by a defined process with escalation | Sanctions Screening Operations | Levels 1 to 3 as in the unit procedure | Alert dispositions |
| Freeze property and report and disclose as required | Head of Sanctions and Payments Compliance; Chief Anti-Money Laundering Officer | Freeze and report procedure; link into Undertow | Freeze records; reports |
| Restrict dealings in sectors and goods under specific measures | Business heads; Trade Finance | Trade finance checklists, goods screening | Checklist records |
| Keep records, train and test | AML Governance; Internal Audit | Training; independent testing | Reports |

## Oversight

Compliance reviews screening effectiveness at the AML/ATF Oversight Committee, using results that Sanctions and Payments Compliance report. Changes to screening thresholds are made by the Sanctions Tuning Committee and Compliance receives them for challenge. Compliance does not operate the screening engine.

## Known gaps and remediation

| Gap | Remediation | Owner | Target date |
|---|---|---|---|
| Vessel and goods screening in trade finance relies on manual checks | Automate with Tradewind data in Breakwater | Head of Trade Finance with Payments Technology | 2027-04-30 |
| Wealth account screening runs overnight, not in real time for new accounts | Real-time call from Compass onboarding | Wealth AML Lead | 2027-02-26 |
| Independent effectiveness test last covered the payments channel only | Extend scope to clients and trade | Chief Auditor | 2027-03-31 |

## Review

The mapping is reviewed after each new Special Economic Measures Act regulation, and at least once a year.
