---
title: "Quarterdeck System Overview"
id: board-portal-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.9"
effective: 2026-04-20
review: 2027-04-20
summary: "What Quarterdeck, the board and committee portal, does, how it is hosted and what it connects to."
systems: [board-portal, records]
policies: [board-mandate, records-retention, data-classification, cloud-standard]
related: [records-system-overview, board-mandate, audit-mgmt-system-overview, legal-matters-system-overview, collab-system-overview]
---

# Quarterdeck System Overview

## Purpose

Quarterdeck is the secure portal the Corporate Secretary uses to prepare, distribute and archive papers for the Board of Directors and its committees. Directors and executives use it to read papers on a tablet or browser, annotate privately, vote on written resolutions and sign documents. It replaces emailed attachments so that confidential papers stay in one controlled place. It supports the practices in the *Board Mandate and Corporate Governance Guidelines*. It is a **resilience tier 3** system, because a loss of access on the day of a meeting has a high visibility even if it has no wider effect.

## Business ownership

| Role | Responsibility |
|---|---|
| Corporate Secretary | Business owner and administrator |
| General Counsel | Owner of governance records |
| Head of Application Engineering | Technology owner and vendor manager |
| Chief Information Security Officer | Security standards for the portal |

## Users

Directors, the Chair of the Board, the President and Chief Executive Officer and executives who present, committee secretaries and the Corporate Secretary's team. Internal Audit has read-only access to the Audit Committee's material. External auditors are given access to specific folders for a defined period.

## Architecture and hosting

Quarterdeck is a software-as-a-service application hosted by the vendor in Canada. It offers book building, version control of papers, annotations kept private to each user, secure offline reading, voting and e-signature. Directors, who are not employees, authenticate with a separate, strong multi-factor sign-in, while employees use Helm single sign-on. Devices are managed or restricted by policy, and the vendor can remotely remove a downloaded book from a lost device.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Archive Bay | Out | Approved papers, minutes and resolutions after each meeting, for the permanent record |
| Helm | In | Employee identity and group membership |

## Data

Board papers include confidential and material non-public information, including financial results, strategic transactions and supervisory correspondence. They are handled at the highest level under the *Data Classification and Handling Standard*. Papers are retained under the *Records Management and Retention Policy*; directors' private annotations are removed after each cycle.

## Support and change

Releases follow the vendor's schedule, with testing by the Corporate Secretary's team before a board cycle. No changes are made in the week before a meeting. Support for directors is handled by a dedicated, vetted team.

## Resilience

Quarterdeck depends on the vendor's recovery arrangements, reviewed annually. As a tier 3 system it has no separate disaster recovery plan; the Corporate Secretary keeps an offline contingency set of papers for each meeting.
