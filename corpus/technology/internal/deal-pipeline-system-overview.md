---
title: "Bowline System Overview"
id: deal-pipeline-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.7"
effective: 2026-03-16
review: 2027-03-16
summary: "What Bowline, the investment banking pipeline and conflicts clearance system, does, how it is configured and what it connects to."
systems: [deal-pipeline, lighthouse, controlroom]
policies: [information-barriers, conflicts-of-interest, data-classification, cloud-standard]
related: [controlroom-system-overview, lighthouse-system-overview, information-barriers, conflicts-of-interest, controlroom-runbook]
---

# Bowline System Overview

## Purpose

Bowline is the system Investment Banking uses to track mandates from first idea to closing, to clear conflicts before a team starts work, and to give each live deal a controlled workspace. It records who is on a deal team, which counterparties and securities are involved, the stage of each mandate and the fee expectations that feed the bank's pipeline reporting. It is also where bankers record the information needed for the Control Room to place a name on the watch or restricted list.

Bowline is a **resilience tier 3** system. A short outage delays conflict clearance and pipeline updates but doesn't stop trading or client service.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Investment Banking | Pipeline data quality and deal-team usage |
| Chief Compliance Officer | Owner of the conflicts and information barrier controls the system supports |
| Head of Application Engineering | Technology owner, vendor management |

## Users

Investment bankers across M&A, equity capital markets and debt capital markets, Corporate Banking coverage bankers, the Control Room team and deal-team administrators. Access is by deal team: a banker sees only the deals they are staffed on, plus the pipeline summary for their sector, in line with the *Information Barriers and Control Room Policy*.

## Architecture and hosting

Bowline is a software-as-a-service application hosted by the vendor in Canada, integrated with Helm for single sign-on. Role and deal-team membership is held in Bowline and exported for audit. The vendor environment is configured by Application Engineering with Investment Banking operations; the vendor does not have access to deal content beyond support needs.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lighthouse | Both | Client and prospect records in; deal relationship summaries out |
| Watchkeeper | Out | New mandates and wall-crossings for watch and restricted lists |
| Helm | In | Single sign-on and group membership |

Conflict checks run against the client records in Lighthouse and the conflicts register, and the results are logged for the Conflicts Committee.

## Data

Bowline holds material non-public information about transactions and is the most sensitive data set in the Capital Markets division. It is classified at the highest handling level under the *Data Classification and Handling Standard*, and deal workspaces are retained under the *Records Management and Retention Policy*. Deal names in notifications are codenames.

## Support and change

Releases are delivered by the vendor monthly and tested in a sandbox by Investment Banking operations before the Change Advisory Board approves production configuration changes. Service desk requests go through Deckhand. Because the vendor is a third party, Bowline is subject to the *Third-Party Risk Management Policy* and appears in Convoy.

## Resilience

Bowline relies on the vendor's resilience arrangements, which Technology Resilience reviews with the vendor each year. Because it is tier 3, it does not have a separate Juniper Bay recovery plan; the vendor's recovery commitments are recorded in the service agreement and in Lifeboat.
