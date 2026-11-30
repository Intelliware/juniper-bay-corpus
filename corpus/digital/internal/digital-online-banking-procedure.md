---
title: "Shorefront Maintenance Window and Banner Procedure"
id: digital-online-banking-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Online Banking"
version: "1.6"
effective: 2026-05-18
review: 2027-05-18
summary: "How the Online Banking unit plans a maintenance window for Shorefront, informs clients with banners and closes the window."
systems: [webbank, api-gateway]
related: [webbank-runbook, digital-online-banking-overview, webbank-system-overview, accessibility-digital]
---

# Shorefront Maintenance Window and Banner Procedure

## Purpose

This procedure sets out how Online Banking plans and runs a maintenance window on Shorefront and how it tells clients. It applies to planned work that makes the application unavailable or degrades it. It supports the *Technology Change Management Standard* and the *Digital Channel Security and Accessibility Standard*.

## Roles

| Role | Responsibility |
|---|---|
| Change owner | Raises the change and runs the window |
| Head of Online Banking | Approves the window and the client message |
| Content designer | Writes and publishes the banner in both official languages |
| Accessibility reviewer | Checks the banner and maintenance page |
| Contact centre liaison | Briefs the Contact Centre on the window |
| Site reliability on-call | Monitors and communicates |

## Steps

1. **Raise the change** in Deckhand with the scope, the expected client impact and a rollback plan. The change is reviewed by the Change Advisory Board.
2. **Choose the window.** Use the Sunday early morning standing window unless the work cannot wait. Avoid payday, month end, tax slip publication and freeze periods.
3. **Draft the message.** The content designer writes a banner and a maintenance page in English and French in plain language, naming the date, time and what is affected. The accessibility reviewer checks reading level, contrast and screen reader behaviour.
4. **Approve and publish the banner** at least seven days before the window. A reminder banner is published 24 hours before.
5. **Brief the Contact Centre** and send the Mobile Banking team a note so the app status banner can point clients to the app.
6. **Run a pre-window check:** confirm backups, the rollback path and that statement generation is not scheduled.
7. **Start the window.** Switch on the maintenance page through the admin console; confirm that the page is served from the content delivery network and not from the application.
8. **Perform the work** and test with the synthetic journeys.
9. **Close the window.** Switch off the maintenance page, flush the content delivery network cache, remove banners and confirm the journeys are green.
10. **Review.** Record the actual window, any overrun and client contact volume.

## Controls

- A window is not started without an approved change and a tested rollback.
- Banners and pages are available in both official languages and are accessible.
- Overruns of more than 30 minutes are reported to the Head of Online Banking and treated as incidents.

## Records

The change record, banner copy, accessibility check and the review are retained under the *Records Management and Retention Policy*.
