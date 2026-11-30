---
title: "Data Classification and Handling Standard"
id: "data-classification"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Data and Analytics Officer"
version: "3.0"
effective: 2026-02-10
review: 2027-02-10
summary: "The four data classification levels used at Juniper Bay and the handling rules for each."
policies: [data-classification, data-governance-policy]
related: [data-governance-policy, info-security-policy, cloud-standard, tidewater-system-overview]
---

# Data Classification and Handling Standard

## Purpose and scope

This standard defines how information is classified and handled so that it receives protection proportionate to its sensitivity. It supports PIPEDA and applies to all information in any form, wherever it is held or processed.

## Roles

- **Data owners** classify their data and approve access.
- **Information creators** mark documents and exports according to the classification.
- **Cyber Security** maintains the technical controls, including data loss prevention.
- **Chief Privacy Officer** advises on personal information handling.

## Classification levels

| Level | Description | Examples |
|---|---|---|
| Public | Approved for release outside the bank | Product brochures, annual report |
| Internal | For employee use; limited harm if disclosed | Policies, procedures, system overviews |
| Confidential | Sensitive business information; disclosure would harm the bank | Strategy, budgets, recovery plans, incident reviews, committee minutes |
| Confidential – Client | Personal and financial information about clients | Account balances, transactions, identification documents |

Restricted handling applies to authentication secrets, encryption keys and certain regulated data, with stricter controls inside Confidential.

## Handling requirements

1. **Labelling.** Documents and exports carry their classification in the header or file name; systems tag data by classification in the catalogue on Tributary.
2. **Storage.** Confidential and Confidential – Client data is stored only in approved repositories, encrypted at rest.
3. **Transmission.** Encryption in transit is mandatory for all but Public information; external email of Confidential – Client data uses an approved secure channel.
4. **Access.** Access is by role through Helm and based on need to know.
5. **Use in AI tools.** Only Internal or lower information may be used in tools not approved for higher classifications; approved platforms are listed by the Data and AI Governance Council.
6. **Test data.** Production Confidential – Client data is not used in test environments without masking.
7. **Disposal.** Disposal follows the retention schedule; media is sanitised.
8. **Downgrading.** Only the owner may reclassify information to a lower level, and a record is kept.

## Exceptions, monitoring and review

Exceptions need the data owner's and Chief Information Security Officer's approval. Data loss prevention alerts are monitored by Cyber Security. The standard is reviewed annually by the Chief Data and Analytics Officer.
