---
title: "Signal Flag System Overview"
id: notify-system-overview
division: digital
classification: internal
doc_type: system-overview
owner: "Head of Mobile Banking"
version: "2.2"
effective: 2026-03-16
review: 2027-03-16
summary: "What Signal Flag, the client notifications platform, does, how it is built and run, and what it connects to."
systems: [notify, gull, beacon, tidewater, cardinal]
policies: [bcm-standard, privacy-policy, change-mgmt-standard]
refers_to: [notify-recovery-plan]
related: [notify-runbook, gull-system-overview, beacon-system-overview, digital-mobile-banking-overview]
---

# Signal Flag System Overview

## Purpose

Signal Flag sends client notifications: push, SMS and email alerts for transactions, fraud, security events and statements, plus service messages. It is the way the bank tells a client that something has happened on their account. It is a **resilience tier 2** system, but fraud alerts are given priority handling because clients use them to confirm or dispute card activity.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Business owner |
| Head of Mobile Banking | Service owner |
| Head of Fraud Operations | Owner of fraud alert content and timeliness requirements |
| Chief Privacy Officer | Owner of consent and marketing-message rules |
| Head of IT Service Management | Incident, problem and change processes |

## Users

Clients receive messages; the Gull app shows a message inbox. Operations staff use a console to inspect delivery status and to send operational messages. Product teams define templates and triggers.

## Architecture and hosting

Signal Flag is built in-house on the public cloud provider's messaging services. Events arrive from Beacon (fraud and payment decisions), Cardinal (card events), Tidewater (transaction and balance events) and Gull (security events). A rules layer decides which messages to send based on client preferences and regulatory requirements, and a template service renders messages in English and French. Channel adapters deliver through push services, SMS carriers and an email provider. Each message has an idempotency key so that a replay does not send duplicates.

Queues are separated by priority class: fraud and security alerts, transaction alerts, statements and servicing, and marketing. Messages in the lowest class are held first when capacity is constrained.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Beacon | In | Fraud and payment event triggers |
| Cardinal | In | Card events and statement triggers |
| Tidewater | In | Balance and transaction events |
| Gull | Both | Push registration, security events, inbox |
| External carriers | Out | SMS and push delivery |

## Data

Messages may include sensitive information such as masked account numbers and transaction amounts. Contents are limited to what the *Data Classification and Handling Standard* permits for each channel: SMS and push messages carry less detail than in-app messages. Data is **Confidential – Client**.

## Support and change

Changes follow the *Technology Change Management Standard*. Changes to fraud alert paths are made only in the standing change window and need Fraud Operations sign-off. Operation, queue alarms and carrier handling are in the *Signal Flag Operations Runbook*.

## Resilience

Signal Flag's recovery objectives, queue replay design and test results are in the confidential *Signal Flag Disaster Recovery and Resilience Plan*. The Fraud Operations team keeps a manual calling procedure as a fallback.
