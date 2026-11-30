---
title: "Credit Card Application Decisioning"
id: sop-card-application-decisioning
division: retail
classification: internal
doc_type: sop
owner: "Head of Retail Credit Risk Strategy"
version: "2.3"
effective: 2026-01-19
review: 2027-01-19
summary: "How credit card applications are decided automatically in Pilot, how the refer queue is reviewed, how overrides are documented and how limits are assigned."
systems: [pilot, bureau-gateway, cardinal]
products: [credit-card, cash-back-card, travel-rewards-card, low-rate-card]
policies: [retail-credit-policy, kyc-standard, fair-treatment]
refers_to: [retail-application-scorecard, retail-application-scorecard-parameters]
related: [credit-card-operating-guide, credit-card-pricing-and-parameters, sop-newcomer-account-opening, sop-card-limit-increase-consent]
---

# Credit Card Application Decisioning

## Purpose

This procedure describes how a personal credit card application moves from submission to decision: the automated route, the manual refer queue, verification, overrides and the assignment of a starting limit.

## Scope

All personal card applications received through branches, the contact centre, Gangway and the mobile app. Secured cards and newcomer applications with no bureau history also follow *Newcomer Account Opening and Credit Card without History*.

## Roles

| Role | Responsibility |
|---|---|
| Retail Credit Underwriter | Works the refer queue and makes manual decisions |
| Senior Credit Underwriter | Approves overrides within authority |
| Credit Operations Analyst | Monitors the engine and the queue, runs verification calls |
| Retail Credit Risk Strategy Analyst | Reviews override and decision quality |
| Head of Retail Credit Risk Strategy | Owns the procedure and approves exceptions |

## Trigger and frequency

An application is submitted and consent to a credit check is recorded. Decisions run continuously; the refer queue is staffed from 08:00 to 20:00 ET on business days.

## Before you start

Know the scorecard and policy rules described in *Retail Application Scorecard and Credit Limit Assignment*. Calibrated cut-offs and limit grids are in its *Parameter Schedule* and the card pricing document; they are not repeated here.

## Procedure

1. **Receive the application.** Pilot receives the application and checks mandatory fields and consent. An incomplete application is returned to the channel with a message to the client.
2. **Call the bureau.** Pilot requests the report through Bureau Gateway. If the bureau does not answer, the application waits in a retry state for a short period and then moves to refer.
3. **Run the decision.** Pilot applies policy rules, then the scorecard, and returns approve, decline or refer with reason codes.
4. **Automated approval.** For approved applications Pilot assigns the starting limit from the limit grid and sends the account set-up to Cardinal, which issues the card.
5. **Automated decline.** Pilot generates the decline notice with the principal reasons and the bureau details required by law. The client has the right to a review.
6. **Work the refer queue.** The Retail Credit Underwriter takes the oldest item, reviews the bureau file, identity result and policy flags.
7. **Verify.** Where policy requires income or identity verification the Credit Operations Analyst calls the client or requests documents. A file is held for five business days awaiting information, then declined as incomplete.
8. **Decide manually.** The underwriter selects approve or decline in Pilot and sets the limit within the grid for the score band.
9. **Override.** To go against the system outcome, the underwriter records an override with a reason from the approved list. The Senior Credit Underwriter approves in Pilot before the decision is released.
10. **Issue.** Approved files go to Cardinal for issue; the client receives the card and welcome materials.

## Controls

- Pilot prevents a manual approval where a hard policy rule is triggered, such as an identity failure.
- Overrides require a second approver and are limited by the authority in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*.
- Monthly review of all overrides and a sample of declines by Retail Credit Risk Strategy; the override rate is reported to the Retail Credit Risk Committee equivalent forum.
- Engine changes are tested before release under the *Model Risk Management Policy*.

## Exceptions and escalation

If Pilot or Bureau Gateway is down, the Credit Operations Analyst switches affected channels to a referred-only message and informs the Head of Retail Credit Risk Strategy within 30 minutes. Applicants who complain about a decline go to *Complaint Handling and Escalation*. Suspected application fraud goes to Fraud Operations.

## Records

The application, bureau report reference, decision, reason codes, overrides and verification evidence are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Automated decisions return in seconds; refer items are decided within one business day of complete information. Measures: auto-decision rate, refer queue age, override rate and approval rate by channel.

## Related documents

*Retail Application Scorecard and Credit Limit Assignment* and its *Parameter Schedule*; *Credit card (all personal cards): Staff Operating Guide*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-05-19 | Hold period for missing information standardised | Head of Retail Credit Risk Strategy |
| 2.3 | 2026-01-19 | Bureau outage rule added | Head of Retail Credit Risk Strategy |
