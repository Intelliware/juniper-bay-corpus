---
title: "Earshot System Overview"
id: comms-surveillance-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.8"
effective: 2026-03-30
review: 2027-03-30
summary: "What Earshot, electronic and voice communications capture and surveillance, does, how it is hosted and what it connects to."
systems: [comms-surveillance, controlroom, chorus, collab]
policies: [records-retention, privacy-policy, data-classification, cloud-standard]
related: [controlroom-system-overview, chorus-system-overview, collab-system-overview, records-retention, privacy-policy]
---

# Earshot System Overview

## Purpose

Earshot captures, retains and monitors communications by registered staff. It records trading-floor and advisor telephone lines, collects email, chat and collaboration messages, and applies lexicon and behavioural rules that raise alerts for review by Compliance. It supports record-keeping obligations of the securities dealers, the supervision duties of Wealth Compliance and Capital Markets Compliance, and investigations by Legal and Employee Relations. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Compliance Officer | Business owner |
| Head of Wealth Compliance | Supervision of advisors and direct investing staff |
| Head of Capital Markets Surveillance | Supervision of trading staff |
| Head of Application Engineering | Technology owner and vendor management |
| Head of Infrastructure and Cloud | Owns the Crow's Nest connection |

## Users

Compliance reviewers, surveillance analysts, the Control Room, Legal and Employee Relations investigators. Access to communications content is limited, logged and granted by case. Staff whose communications are captured are listed by role (registered representatives, traders, investment bankers) and notified under the *Enterprise Privacy Policy* and the *Code of Business Conduct and Ethics*.

## Architecture and hosting

Earshot is a software-as-a-service product hosted by the vendor in Canada. It has capture connectors for voice recordings, chat and email, a normalisation and transcription layer, a lexicon and behavioural alerting engine and a review case manager. Voice recordings are transcribed automatically and the original recording is kept as the record. The service is reached through Helm single sign-on, and the capture connectors authenticate with service accounts managed under the *Access Control Standard*.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crow's Nest | In | Email, chat and meeting messages for in-scope users |
| Chorus | In | Contact-centre and advisor call recordings in scope for supervision |
| Watchkeeper | Out | Communications alerts linked to trading alerts |
| Helm | In | Identity and group membership for in-scope staff |

## Data

Earshot holds the content of communications and so contains personal information of staff and clients. It is the most privacy-sensitive repository in Compliance and is treated at the highest handling level under the *Data Classification and Handling Standard*. Retention follows the *Records Management and Retention Policy*, with legal holds applied through Archive Bay.

## Support and change

Releases come from the vendor and are tested by Application Engineering with Compliance. Lexicon changes are made by Compliance under change control. Because the vendor is a third party, Earshot is recorded in Convoy and reviewed under the *Third-Party Risk Management Policy*.

## Resilience

Capture is the critical function: the Crow's Nest and Chorus connectors buffer messages for a period if Earshot is unreachable, and the vendor's resilience arrangements are reviewed by Technology Resilience annually. Earshot is tier 3 and has no separate Juniper Bay recovery plan.
