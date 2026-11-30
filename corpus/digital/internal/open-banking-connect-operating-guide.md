---
title: "Connected Apps: Staff Operating Guide"
id: open-banking-connect-operating-guide
division: digital
classification: internal
doc_type: product-guide
owner: "Head of Open banking Products, Digital Banking"
version: "1.2"
effective: 2026-09-28
review: 2027-09-28
summary: "Staff guide to Connected Apps: eligibility, how to help a client manage consent, servicing, exceptions, escalation and systems."
systems: [open-banking, gull, webbank, api-gateway]
products: [open-banking-connect]
related: [open-banking-connect-product-sheet, open-banking-system-overview, open-banking-runbook, mobile-app-operating-guide]
---

# Connected Apps: Staff Operating Guide

## Purpose

This guide helps staff support clients who use Connected Apps to share account data with accredited apps under Canada's consumer-driven banking framework. Staff do not set up connections for clients; they help clients understand and manage their consents. The client page is *Connected Apps*; the platform is described in the *Openwater System Overview*.

## Eligibility

- Personal clients with an eligible account who use the mobile app or online banking.
- The client must authenticate with the bank themselves to give consent. Staff must never give consent on the client's behalf.
- The accredited app must be listed on the accredited-party registry. Staff cannot add an app.

## How it works for the client

1. The client chooses to connect an accredited app.
2. The app redirects the client to Juniper Bay, where they sign in.
3. The client sees what data is requested, for what purpose and for how long.
4. The client approves or declines.
5. The client can see and stop any connection in the app's Connected Apps list or in online banking.

## Helping a client

- **Where do I see my connections?** In the app, under Profile and Connected Apps, or in online banking in the security settings.
- **Stop sharing.** The client selects the connection and chooses to stop sharing. It takes effect immediately for new data requests.
- **App says it cannot connect.** Check that the app is accredited, that the client is using the bank's sign-in and that the client's account type is supported.
- **Unexpected connection.** If the client does not recognize a connection, they should stop it. Staff then treat it as potential account takeover and refer it to Fraud Operations.
- **Questions about what the app does with data.** Staff explain that the bank cannot control the app; the client should check the app's own terms and can complain to the app provider or the regulator.

## Exceptions

- Staff must never ask a client for the credentials they use for a connected app.
- Joint accounts need the consent of the holder whose authority is required; the app screens explain this.
- A client who wants to stop all data sharing can stop each connection.

## Escalation

Consent issues go to the Open Banking operations team through the service desk. Any report that sharing continued after a client stopped it is treated as an incident and goes the same hour to the Head of Open Banking (consumer-driven banking) and the Privacy Office. Complaints are handled under the *Complaint Handling Policy*.

## Systems used

Openwater, Gull, Shorefront, Causeway, Mooring and Signal Flag.
