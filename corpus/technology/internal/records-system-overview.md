---
title: "Archive Bay System Overview"
id: records-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-04-06
review: 2027-04-06
summary: "What Archive Bay, the enterprise records and document management system, does, how it is hosted and what it connects to."
systems: [records, legal-matters, tributary, private-cloud]
policies: [records-retention, data-classification, privacy-policy, change-mgmt-standard]
related: [records-retention, legal-matters-system-overview, collab-system-overview, board-portal-system-overview, tributary-system-overview]
---

# Archive Bay System Overview

## Purpose

Archive Bay is the bank's enterprise records and document management platform. It stores official records such as agreements, board and committee records, regulatory correspondence and client documents; applies the retention schedule from the *Records Management and Retention Policy*; manages legal holds so that records are not destroyed while litigation or an investigation is pending; and provides search and defensible disposition. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| General Counsel | Business owner; owns the retention schedule |
| Head of Records Management | Process owner; classification and disposition |
| Head of Legal Operations | Legal hold management |
| Head of Application Engineering | Technology owner |
| Head of Infrastructure and Cloud | Runs the storage and hosting on Drydock |

## Users

Records coordinators in each division, Legal, Compliance, Internal Audit, the Corporate Secretary and employees who file records. Access is by classification and division, with access to restricted records granted by the record's custodian.

## Architecture and hosting

Archive Bay is a licensed vendor package hosted on the **Drydock** private cloud. It has a repository with write-once options for records that must not be altered, a retention engine that assigns schedules by record class, a legal hold module, a full-text index and a connector framework. Content is encrypted at rest under the *Cryptography and Key Management Standard*, and the repository is backed up and replicated to the secondary data centre by the platform's standard services.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Brief | Both | Legal matter documents in; legal hold notices and outcomes in both directions |
| Tributary | Out | Metadata and retention status for the enterprise data catalogue |
| Crow's Nest | In | Records declared from collaboration spaces |
| Quarterdeck | In | Board and committee records after each meeting |

## Data

Archive Bay holds records that may include personal information, client data and privileged legal material. Privileged material is segregated and access is limited to Legal. Destruction requires approval by the records custodian and confirmation that no legal hold applies, and the certificate of destruction is itself a record.

## Support and change

Changes follow the *Technology Change Management Standard*. Updates to the retention schedule are approved by the General Counsel and applied by Records Management through a controlled configuration change.

## Resilience

Archive Bay is tier 3. Its data is replicated across the two primary data centres and it has no separate disaster recovery plan; short outages delay filing and retrieval but do not stop business operations.
