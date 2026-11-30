---
title: "Payments Incident Review: Lynx Gateway Certificate Expiry"
id: payments-incident-review-01
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-01-09
summary: "Post-incident review of the 18 December 2025 Severity 1 stall of outbound Lynx payments caused by an expired signing certificate on Lynx Gateway."
systems: [lynx-gateway, current, treasury-ops, beacon]
related: [payments-risk-committee-minutes-2026-01, lynx-payments-pricing-and-parameters, lynx-payments-operating-guide, payments-quarterly-review-fy2026-q1]
---

# Payments Incident Review: Lynx Gateway Certificate Expiry

## Summary

On 18 December 2025 outbound Lynx payments stopped for 74 minutes after a secondary signing certificate on Lynx Gateway expired. The incident was declared Severity 1 under the *Payment Incident Runbook*. 163 Lynx payments with a combined value of CAD 2.64 billion were delayed; none was lost and all settled the same day before the Lynx closing window.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 13:52 | Certificate expires. Lynx Gateway starts rejecting outbound message signatures |
| 14:06 | Payments Operations shift lead sees the Lynx queue growing and raises a ticket |
| 14:15 | Incident commander declares Severity 1 and opens the bridge |
| 14:41 | Technical lead identifies the expired secondary certificate |
| 15:02 | Replacement certificate issued; change approved as an emergency change |
| 15:06 | Replacement installed; outbound flow resumes |
| 15:14 | Test payments confirmed, queue drained |
| 17:20 | Reconciliation complete |

## Client impact

163 payments were delayed by up to 74 minutes. Four institutional clients called about late settlement. Treasury, using Sounding Line, had to hold intraday liquidity longer than planned but no funding was missed. Clients were informed through relationship managers; the communications lead posted updates every 30 minutes.

## Root cause

The Lynx Gateway has a primary and a secondary signing certificate. Only the primary was in the certificate inventory, so no expiry reminder was sent for the secondary. The monitoring alert on queue depth had a 20-minute smoothing window and fired late. Contributing factor: the certificate renewal runbook belonged to a team that had been reorganized.

## What went well

- The bridge was open within nine minutes of the alert.
- The release of delayed high-value payments followed the approval ladder in the *High-Value Payment Approval Limits*, with no shortcuts.
- Treasury was kept informed from the first update.

## What did not go well

- Detection took 13 minutes from expiry to ticket.
- The emergency change path needed two approvers who were hard to reach.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add every Lynx Gateway certificate to the managed certificate inventory with 60-day and 14-day alerts | Head of Payments Technology | 2026-03-31 |
| Reduce queue-depth alert smoothing to 5 minutes | Head of Payments Operations | 2026-01-31 |
| Name an owner and backup for the certificate renewal runbook | Head of Payments Technology | 2026-01-31 |
| Define a standing emergency approver pair for gateway certificate changes | Head of Payments Operations | 2026-02-15 |
