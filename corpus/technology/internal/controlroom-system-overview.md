---
title: "Watchkeeper System Overview"
id: controlroom-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-04-06
review: 2027-04-06
summary: "What Watchkeeper, the Control Room tooling for watch lists, pre-clearance and trade surveillance, does and how it is connected."
systems: [controlroom, deal-pipeline, equities-oms, crestline, ballast, comms-surveillance, private-cloud]
policies: [information-barriers, conflicts-of-interest, bcm-standard, change-mgmt-standard]
refers_to: [controlroom-recovery-plan]
related: [controlroom-runbook, deal-pipeline-system-overview, comms-surveillance-system-overview, equities-oms-system-overview, information-barriers]
---

# Watchkeeper System Overview

## Purpose

Watchkeeper supports the Control Room, the Compliance function that manages information barriers between the public and private sides of Juniper Bay. It holds the **watch list** and **restricted list**, processes **personal trading pre-clearance** requests from registered staff, and runs **trade surveillance** over order, execution and account data to look for patterns such as front-running, spoofing and trading ahead of announcements. It implements the controls in the *Information Barriers and Control Room Policy* and the *Conflicts of Interest Policy*.

It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Compliance Officer | Business owner for control design |
| Head of the Control Room | Day-to-day owner of lists and pre-clearance decisions |
| Head of Capital Markets Surveillance | Surveillance scenario tuning and alert review |
| Head of Application Engineering | Technology owner |

## Architecture and hosting

Watchkeeper is a licensed vendor package on the **Drydock** private cloud. It comprises a list management service with a published, cached restricted-list interface, a pre-clearance workflow that checks a request against lists, holding periods and the requester's accounts, and a surveillance engine that runs scheduled scenarios against data loaded from the trading platforms. Alerts go to a case manager used by surveillance analysts.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Bowline | In | New mandates, deal codenames and wall-crossings |
| Spinnaker | Both | Restricted list out; orders and executions in |
| Crestline | Both | Restricted list out; trade data in |
| Ballast | In | Employee brokerage account trades and holdings |
| Earshot | Both | Communications alerts linked to trade alerts |

## Data

Watchkeeper holds some of the bank's most sensitive information: the identity of companies subject to confidential transactions and the personal trading of staff. Access is limited to Control Room and surveillance staff and reviewed quarterly under the *Access Control Standard*. List contents are never copied into email or chat.

## Support and change

Surveillance scenario changes are controlled by Compliance with model-risk-style testing, and technology changes follow the *Technology Change Management Standard*. Routine operation and incident handling are in the *Watchkeeper Operations Runbook*.

## Resilience

The restricted list is cached in the trading platforms so that short outages don't stop trading. Recovery objectives, the manual contingency and the latest test are set out in the confidential *Watchkeeper Disaster Recovery and Resilience Plan*.
