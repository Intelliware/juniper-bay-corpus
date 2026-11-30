---
title: "The Dock System Overview"
id: intranet-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-03-16
review: 2027-03-16
summary: "What The Dock, the employee intranet, does, how it is hosted and what it connects to."
systems: [intranet, helm-iam, crewlist]
policies: [hybrid-work, accessibility-policy, data-classification, cloud-standard]
related: [collab-system-overview, crewlist-system-overview, helm-iam-system-overview, accessibility-policy, records-system-overview]
---

# The Dock System Overview

## Purpose

The Dock is the employee intranet. It carries bank-wide news, the policy library, the staff directory, divisional pages, forms and service links, and is the first place staff look for how to do something. The policy library is the authoritative source for current policies, standards and procedures, so staff always read the approved version rather than a copy. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| General Counsel | Business owner of the policy library content |
| Head of Corporate Communications and Brand | News, design and editorial standards |
| Head of IT Service Management | Navigation and service links |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

All employees and contractors. Content publishers in each division are trained and approved. Branch and contact-centre staff use The Dock heavily for product guides, so it is also a frontline tool. Access is by Helm single sign-on, and it can be reached from the corporate network and from managed devices under the *Hybrid Work Policy*.

## Architecture and hosting

The Dock is a software-as-a-service intranet platform hosted by the vendor in Canada. Content is held in structured pages, with templates for policies that show owner, approver, version and review date. Search spans pages, policies and the directory. The platform meets the accessibility requirements in the *Accessibility Policy*, and publishers are expected to supply alternative text and plain-language summaries.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Helm | In | Single sign-on, group membership for audience targeting |
| Crewlist | In | Employee directory, organization chart and tenure for personalised news |

Policy documents are published from their owners' approved versions; the policy library links to the controlled copy rather than holding unmanaged uploads.

## Data

The Dock holds internal content, classified Internal under the *Data Classification and Handling Standard*. Confidential material must not be posted; restricted divisional pages are limited by audience group. Employee photographs and directory details are used under the *Enterprise Privacy Policy*.

## Support and change

Releases follow the vendor's schedule. Navigation and template changes are approved by IT Service Management and Corporate Communications. Support requests go through Deckhand.

## Resilience

The Dock relies on the vendor's recovery arrangements, reviewed annually. As a tier 3 system it has no separate disaster recovery plan. During an outage, urgent notices are sent by email and through the continuity channel.
