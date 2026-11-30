---
title: "Juniper Direct Investing: Order Error and Trade Correction Procedure"
id: wealth-direct-investing-procedure
division: wealth
classification: internal
doc_type: procedure
owner: "Head of Direct Investing"
version: "1.3"
effective: 2026-05-04
review: 2027-05-04
summary: "How Trading Support investigates and corrects a client order error on Quay, including approval of rebates and loss records."
systems: [quay, ballast]
products: [direct-investing]
policies: [complaint-handling-policy, incident-mgmt-standard]
related: [wealth-direct-investing-overview, direct-investing-operating-guide, direct-investing-pricing-and-parameters, direct-investing-mobile-rebuild-charter]
---

# Juniper Direct Investing: Order Error and Trade Correction Procedure

## Purpose

This procedure describes how Direct Investing staff investigate an order that a client says was placed in error or executed incorrectly, correct the account where appropriate and record the outcome. It covers client entry errors, platform faults and errors in routing or settlement.

## Roles

| Role | Responsibility |
|---|---|
| Client Support Agent | Logs the report and gathers the facts |
| Trading Support Analyst | Investigates the order trail and proposes the outcome |
| Support Team Lead | Approves corrections within delegated limits |
| Head of Self-directed Products | Approves exceptions and rebates above team lead authority |
| Wealth Operations | Posts corrections in Ballast |

## Steps

1. **Log the report.** The agent opens a case on the same day and records the account, order identifier, time, security, quantity and what the client says went wrong. If the client is vulnerable or the loss is significant, flag the case to the Support Team Lead.
2. **Preserve the evidence.** Trading Support exports the order history from Quay, including the screens shown to the client, the confirmation step and the platform logs.
3. **Classify the cause.**
   - *Client entry error* (mistyped quantity or price, wrong security).
   - *Platform fault* (Quay defect, order duplication, stale quote).
   - *Execution or routing error* (market or broker issue).
   - *Settlement error* (Ballast processing).
4. **Assess the outcome.** For platform faults and execution errors the firm makes the client whole: the Analyst computes the loss against the price the client would have received. For client entry errors the firm does not normally compensate, but may offer goodwill within delegated authority set out in *Juniper Direct Investing: Pricing and Risk Parameters*.
5. **Approve.** The Support Team Lead approves corrections and goodwill within authority; anything above it goes to the Head of Self-directed Products.
6. **Correct.** Wealth Operations posts the correction to the client account through Ballast, using the error account where the firm bears the loss. Trade corrections must be completed the same business day where possible.
7. **Tell the client.** A written response explains what happened and what the firm has done, in plain language, within five business days.
8. **Record.** The case is closed with a reason code and the loss amount in the trade-error log.

## Controls

- Every correction has a second person approving the posting.
- The error account is reconciled daily by Wealth Operations.
- Repeat errors (more than two per client in 12 months) are reported to the Head of Direct Investing.
- Trade-error losses are reported in the quarterly business review.

## Escalation and learning

Suspected platform defects are raised as incidents under the Technology and Cyber Incident Management Standard. Patterns in client entry errors are shared with the product team to drive design changes, including those in the mobile rebuild. A complaint about the outcome follows the Complaint Handling Policy.
