---
title: "Real-Time Payments: Unit Overview"
id: payments-real-time-payments-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Real-Time Payments"
version: "1.2"
effective: 2026-04-15
review: 2027-04-15
summary: "What the Real-Time Payments unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [current, rtr-gateway, beacon, portside, gull]
products: [rtr-payments, request-for-payment]
related: [payments-real-time-payments-procedure, rtr-payments-operating-guide, request-for-payment-operating-guide, real-time-rail-launch-charter]
---

# Real-Time Payments: Unit Overview

## Mandate

The Real-Time Payments unit runs the services that let clients send and receive instant, final payments over Payments Canada's Real-Time Rail (RTR), and the Request for payment service. It is the newest unit in Payments and the one with the fastest growth. The unit is responsible for availability 24 hours a day, every day, which is different from the business-day rails around it.

## Services

- **Real-time payments (Real-Time Rail):** outgoing payments, confirmation of payee, and receipt of incoming payments with remittance data.
- **Request for payment:** a business can ask a payer to pay in real time.
- **Client activation and limit management** for the personal and business channels, including Portside and the Juniper Bay mobile app, Gull.
- **Participant operations:** liaison with Payments Canada on service rules, testing and incidents.

## Teams

| Team | Role |
|---|---|
| Real-Time Operations | 24/7 monitoring, incident response and exception handling |
| Client Activation | Sets up clients, aliases and limits |
| Real-Time Engineering Liaison | Works with Payments Technology on RTR Gateway changes and capacity |
| Real-time Products | Owns product rules and the operating guides |

## Key processes

1. **Initiation.** A payment is created in Portside or Gull and sent to Current.
2. **Fraud scoring.** Beacon scores the payment before release. Higher-risk payments are declined or stepped up for authentication.
3. **Send.** Current passes the ISO 20022 message to RTR Gateway, which sends it to the exchange and returns a confirmation in seconds.
4. **Receive.** Incoming payments are validated, credited to the account in Tidewater and confirmed to the sender.
5. **Exceptions.** Because payments are final, a mistaken or fraudulent payment cannot be recalled by us alone; Real-Time Operations asks the receiving institution to request a return.

## Service levels

The unit targets continuous availability. Planned maintenance is announced to clients at least five business days ahead. Real-Time Operations is staffed around the clock with an on-call engineer. The service objectives are set in the *Payments Risk Policy: Limits and Delegated Authorities Schedule*.

## Contacts

Clients contact their relationship manager or Payments client support. Staff raise incidents through the Payments Operations bridge. The Head of Real-Time Payments is the escalation point, and *Real-Time Rail Launch: Programme Charter* describes the programme that built and is extending the service.
