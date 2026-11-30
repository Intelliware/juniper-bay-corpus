---
title: "Sanctions Screening Operations: Unit Overview"
id: payments-sanctions-screening-operations-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Sanctions Screening Operations"
version: "1.4"
effective: 2026-04-01
review: 2027-04-01
summary: "What the Sanctions Screening Operations unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [breakwater, current, undertow, tradewind, lighthouse]
policies: [aml-atf-policy]
related: [payments-sanctions-screening-operations-procedure, payments-operating-model, payments-incident-review-04, payments-risk-policy]
---

# Sanctions Screening Operations: Unit Overview

## Mandate

Sanctions Screening Operations makes sure that no payment, client or trade transaction involving Juniper Bay Payments breaches Canadian or applicable international sanctions. It operates Breakwater, the sanctions screening engine, reviews the alerts it raises and manages the lists it screens against. Policy is set by Compliance under the *Enterprise AML/ATF and Sanctions Policy*; the unit executes it.

## Services

- **Payment screening** of wires, Lynx payments, EFT, real-time payments and card-related transactions before release.
- **Client and counterparty screening** at onboarding and whenever lists or client data change.
- **Trade screening** support for letters of credit and guarantees through Tradewind.
- **Alert review** at Level 1 and Level 2, with decisions recorded and quality checked.
- **List management**, including the receipt and loading of official lists and the internal watch list.
- **Tuning support** for the Sanctions Tuning Committee.

## Teams

| Team | Role |
|---|---|
| Level 1 Review | First review of alerts raised by Breakwater |
| Level 2 Review | Senior analysts who decide on potential true matches |
| List Management | Loads and verifies sanctions lists, maintains the internal watch list |
| Screening Quality | Samples decisions, checks consistency, reports quality results |
| Screening Analytics | Supports tuning tests and threshold proposals |

## Key processes

1. **Screen.** Current sends payment details to Breakwater, which compares names and other data against the lists using fuzzy matching.
2. **Alert.** Possible matches become alerts in a queue; the payment waits.
3. **Review.** Level 1 clears obvious false positives or escalates. Level 2 decides the difficult cases and may hold the payment or reject it. The handling follows the *Sanctions Alert Triage Procedure*.
4. **Escalate.** True or likely true matches go to the Head of Sanctions and Payments Compliance, who decides on freezing, blocking and reporting obligations with the Chief Anti-Money Laundering Officer.
5. **Update lists.** List Management applies official updates within the required timelines and re-screens clients and open payments after each change.
6. **Tune.** Thresholds and match settings are reviewed quarterly by the Sanctions Tuning Committee; the numerical settings are in *Sanctions Screening Tuning*, a confidential document.

## Service levels

Alert review is worked within the queue targets set by the head of the unit and reported daily. A sanctions-held payment can never be released under the high-value release approvals; only the sanctions process can clear it.

## Contacts

Contact the Level 2 Review lead for urgent alerts, and the Head of Sanctions Screening Operations for process escalation. Policy questions go to the Head of Sanctions and Payments Compliance.
