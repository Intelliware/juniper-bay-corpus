---
title: "Derivative Collateral Margin Calls"
id: sop-collateral-margin-calls
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Prime Services and Securities Lending"
version: "2.2"
effective: 2026-06-15
review: 2027-06-15
summary: "How daily exposure is calculated, margin is called and delivered under credit support annexes, disputes are resolved and eligible collateral is substituted."
systems: [collateral-mgmt, crestline]
policies: [market-risk-policy, trading-limits-policy]
refers_to: [counterparty-credit-exposure, counterparty-credit-exposure-parameters, securities-lending-collateral, securities-lending-collateral-parameters]
related: [prime-brokerage-operating-guide, rates-derivatives-operating-guide, capital-markets-prime-services-and-securities-lending-overview, collateral-optimization-charter]
---

# Derivative Collateral Margin Calls

## Purpose

Most derivative contracts are covered by a credit support annex, which requires the party that is out of the money to post collateral to the other. This procedure sets how the Prime Services and Securities Lending desk calculates exposure each day, calls or returns margin, settles disputes and substitutes collateral, so that credit risk to counterparties stays covered.

## Scope

Bilateral over-the-counter derivatives with credit support annexes, valued in Crestline and managed in Margin Call. Cleared derivatives are handled by clearing house rules. Securities lending collateral follows the same steps for delivery and substitution.

## Roles

| Role | Responsibility |
|---|---|
| Collateral analyst | Runs the exposure, issues and receives calls, agrees amounts |
| Collateral team lead | Resolves disputes, approves eligible collateral exceptions |
| Credit analyst | Advises on counterparty status and rating triggers |
| Treasury Operations dealer | Funds and moves cash collateral and securities |
| Head of Prime Services and Securities Lending | Owns the procedure |

## Trigger and frequency

Daily on business days, per agreement, with agreements marked more often on stressed days.

## Before you start

You need the credit support annex terms in Margin Call: threshold, minimum transfer amount, independent amount, rounding, eligible collateral and the valuation agent. Check that Crestline valuations have been loaded for the prior day.

## Procedure

1. **Calculate exposure.** Margin Call takes the portfolio valuation from Crestline for each agreement and computes the net exposure, collateral held and the amount to call or return, applying threshold and minimum transfer amount.
2. **Check eligibility.** Confirm that collateral held and proposed is eligible and haircut as the annex and the haircut table in *Securities Lending Fees and Collateral Haircuts* require.
3. **Issue the call.** Send the call to the counterparty before the notification deadline in the annex. Include the amount, the valuation date and the portfolio reconciled.
4. **Agree the amount.** If the counterparty agrees, record the agreed amount. If its valuation differs, follow the dispute steps.
5. **Settle.** Cash is moved by the Treasury Operations dealer; securities by custody instruction. Confirm receipt or delivery on the same or next day, as the annex states.
6. **Dispute.** If the difference is above the dispute threshold, transfer the undisputed amount, reconcile trade by trade with the counterparty and, if not solved within the annex period, obtain quotes from reference market-makers under the annex procedure. Tell the team lead on the first day of a dispute.
7. **Substitute.** When a counterparty asks to replace posted collateral, check eligibility, valuation and concentration, and approve or reject within the annex period. Return of the old collateral follows delivery of the new.
8. **Report.** Publish the daily collateral report with calls, disputes and fails to Credit Risk and Treasury, and report counterparty exposure usage against the limits set under *Counterparty Credit Exposure and SA-CCR: Parameter Schedule*.

## Controls

Second-person approval of any call or return above the delegated amount; reconciliation of collateral held in Margin Call to custodian statements each day; independent check of annex terms entered at set-up; monthly review of disputes by age.

## Exceptions and escalation

Failed deliveries, disputes older than the annex period and counterparties missing calls are escalated to the team lead on the day, and to the Head of Prime Services and Securities Lending and Credit Risk if they persist for two business days.

## Records

Annex terms, calls, agreements, instructions and dispute files are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Calls issued before the deadline, collateral settled on time, disputes by age, fails and uncollateralised exposure.

## Related documents

*Prime Services: Staff Operating Guide*, *Counterparty Credit Exposure and SA-CCR*, *Collateral Optimization: Programme Charter*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-10-13 | Dispute procedure aligned to annex | Head of Prime Services and Securities Lending |
| 2.2 | 2026-06-15 | Substitution step added | Head of Prime Services and Securities Lending |
