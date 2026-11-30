---
title: "Bearings System Overview"
id: facilities-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.5"
effective: 2026-03-09
review: 2027-03-09
summary: "What Bearings, the real estate and facilities system, does, how it is hosted and what it connects to."
systems: [facilities, helm-iam]
policies: [physical-security, hybrid-work, accessibility-policy, cloud-standard]
related: [helm-iam-system-overview, physical-security, hybrid-work, intranet-system-overview, accessibility-policy]
---

# Bearings System Overview

## Purpose

Bearings is the system Real Estate and Facilities uses to manage the bank's property portfolio and workplaces. It holds the lease and owned property register with critical dates, floor plans and space inventory, desk and meeting-room booking, maintenance and service requests, and the integration with the badge system for physical access. It supports the workplace model in the *Hybrid Work Policy* and the access rules in the *Physical Security Standard*. It is a **resilience tier 4** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President and Chief Executive Officer | Executive owner for the Corporate Office |
| Head of Real Estate and Facilities | Business owner and process owner |
| Head of Corporate Security | Owner of the physical access rules |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

All employees use the booking and request features through the Dock and the mobile app. Facilities managers, property managers, space planners and Corporate Security staff use the back-office functions. Landlords and contractors have limited access to their own service requests.

## Architecture and hosting

Bearings is a software-as-a-service application hosted by the vendor in Canada. It has a portfolio module for leases and owned property, a space module with floor plans and occupancy analytics, a booking module and a work order module used by facilities service providers. Employees sign in with Helm, and Helm group membership drives which floors and zones a person is entitled to book and to enter.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Helm | Both | Identity and groups in; access entitlements for the badge system out |

Badge readers themselves are operated by Corporate Security and are not a part of Bearings; Bearings passes entitlement changes and receives anonymised occupancy counts.

## Data

Bearings holds lease terms, which are commercially confidential, and employee booking and badge-linked data, which is personal information. Occupancy analytics are aggregated and are not used to assess individual attendance, in line with the *Enterprise Privacy Policy*. Data is classified under the *Data Classification and Handling Standard*.

## Support and change

Releases follow the vendor's schedule. Changes to the entitlement mapping with the badge system need Corporate Security approval. Support requests go through Deckhand.

## Resilience

Bearings relies on the vendor's recovery arrangements, reviewed annually. As a tier 4 system it has no separate disaster recovery plan; doors continue to work on their last known access list if Bearings is unavailable, and bookings can be made on a shared sheet.
