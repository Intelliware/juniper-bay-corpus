---
title: "Daily Trade Break and Unconfirmed Trade Escalation Procedure"
id: capital-markets-capital-markets-middle-office-procedure
division: capital-markets
classification: internal
doc_type: procedure
owner: "Head of Capital Markets Middle Office"
version: "1.1"
effective: 2026-03-09
review: 2027-03-09
summary: "How the Middle Office identifies, ages and escalates trade capture breaks and unconfirmed trades."
systems: [crestline, clearpoint, equities-oms, meridian-risk]
policies: [trading-limits-policy, data-governance-policy]
related: [capital-markets-capital-markets-middle-office-overview, trade-lifecycle-automation-charter, crestline-runbook, capital-markets-quarterly-review-fy2026-q1]
---

# Daily Trade Break and Unconfirmed Trade Escalation Procedure

## Purpose and scope

This procedure sets how the Capital Markets Middle Office finds and resolves differences between front-office trade records in Crestline or Spinnaker and counterparty confirmations or settlement instructions in Clearpoint. It aims to remove breaks quickly, because unresolved breaks produce settlement fails, incorrect risk and P&L errors.

## Definitions

A **trade break** is a difference in any economic term between our record and the counterparty's. An **unconfirmed trade** is one for which a matching confirmation has not been received by the target time for its product.

## Roles

Confirmation analysts, the break team lead, desk heads (or their delegates), Market Risk and Finance product control.

## Procedure

1. **Identify.** Clearpoint matches confirmations overnight and at intraday cut-offs and lists breaks and unconfirmed trades. Analysts start the day with the break log.
2. **Classify.** Each break is classified: our error, counterparty error, missing confirmation or static data. Breaks affecting economic terms are priority.
3. **Contact.** The analyst contacts the counterparty and the trader, with the evidence from the recorded line where necessary.
4. **Correct.** If the error is ours, the trader or booking analyst amends the trade in Crestline with a reason code and second approval; Clearpoint regenerates the confirmation.
5. **Age.** The break log ages items. Breaks older than the agreed ageing thresholds are escalated: to the desk head at the first threshold, to the Head of Capital Markets Middle Office and Market Risk at the second.
6. **Assess impact.** Where a break affects positions or P&L, the Middle Office informs Market Risk and product control the same day.
7. **Report.** A daily ageing report goes to desk heads, and a monthly summary to the Capital Markets Risk Committee.
8. **Root cause.** Recurring breaks are logged for root-cause analysis and feed the Trade Lifecycle Automation programme.

## Controls and records

Four-eyes approval on amendments, immutable audit trail in Crestline, and retention of break logs under the *Records Management and Retention Policy*.
