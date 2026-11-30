---
title: "Margin Calls and Forced Liquidation"
id: sop-margin-calls-and-liquidation
division: wealth
classification: internal
doc_type: sop
owner: "Head of Direct Investing"
version: "2.1"
effective: 2026-03-09
review: 2027-03-09
summary: "How the morning margin deficiency report is worked, margin calls issued, deadlines enforced and positions liquidated, with client communication."
systems: [quay, ballast, notify]
policies: [suitability-standard, fair-treatment]
refers_to: [margin-requirement-calculation, margin-requirement-calculation-parameters]
related: [direct-investing-operating-guide, direct-investing-pricing-and-parameters, wealth-direct-investing-procedure, ciro-rules-compliance-mapping]
---

# Margin Calls and Forced Liquidation

## Purpose

A client who borrows to buy securities must keep enough equity in the account. When market moves leave an account short, the bank has to ask for more money or, if necessary, sell. This procedure describes the morning review, the call, the deadline and the sale, with attention to fair treatment of clients.

## Scope

Margin accounts of Direct Investing clients in Quay, with positions and balances in Ballast. Full-service accounts follow the *Full-Service Brokerage Account: Staff Operating Guide* but use the same margin calculation.

## Roles

| Role | Responsibility |
|---|---|
| Margin Analyst | Runs the deficiency report, issues calls, monitors deadlines |
| Margin Supervisor | Approves extensions and liquidation orders |
| Direct Investing Support Agent | Talks to the client and records the conversation |
| Credit Risk Liaison | Reviews concentrated and large accounts |
| Head of Direct Investing | Owns the procedure |

## Trigger and frequency

The deficiency report is produced from the prior day's close, available by 07:30 ET, and worked before the market opens. An intraday run follows when the market moves sharply.

## Before you start

The margin rates and house rules in the *Margin Requirement Calculation* methodology and its parameter schedule; Quay and Ballast access with margin permissions; the call and sale scripts reviewed by Compliance. Account eligibility and the minimum equity for opening a margin account are in the *Juniper Direct Investing: Pricing and Risk Parameters*. Registered accounts (RRSP, TFSA, FHSA) cannot hold margin and are not on this report.

## Procedure

1. **Run the report.** By 07:30 ET the Margin Analyst reviews the Ballast report listing accounts where equity is less than the margin required, sorted by size of deficiency and by concentration.
2. **Verify.** The Analyst checks stale prices, corporate actions, pending deposits and journals. A deficiency caused by a data error is corrected and removed.
3. **Classify.** The Analyst separates the accounts into ones due a standard call, ones already in call and ones in breach of the call deadline. Accounts where a position is on the reduced margin list but the list changed that week are reviewed for the new rate.
4. **Issue the call.** The Analyst issues the margin call in Ballast, and Signal Flag sends a notice by email and push notification, stating the amount, the deadline and the consequences. The Support Agent phones clients with a large call or who have not responded.
5. **Record the conversation.** The Support Agent records the contact, any promise to pay and the client's choice: deposit funds, sell positions or transfer assets.
6. **Monitor the deadline.** The call deadline is set by house policy in the parameter schedule. The Analyst checks funds received and positions closed at midday and at the close.
7. **Extension.** A client who asks for more time may be given one extension by the Margin Supervisor if funds are confirmed to be on their way and the account has not hit a trigger for immediate action. The reason is recorded.
8. **Immediate action.** If a position falls sharply, the account becomes critically undermargined or a security is halted, the Supervisor may authorise action without a call; the client is notified straight away.
9. **Liquidate.** If the call is not met by the deadline, the Supervisor signs the liquidation order in Ballast. The Analyst sells positions in the order that cures the deficiency with the least harm, usually the largest and most liquid first, and avoids selling more than needed. Orders go through Quay.
10. **Notify the client.** The same day the Support Agent calls the client and Signal Flag sends the trade confirmation with a plain explanation of what happened and the right to speak to a supervisor.
11. **Handle residual debit.** If a debit remains after liquidation, the account is restricted and the debit is moved to collections, with a reasonable repayment arrangement offered.
12. **Review.** The Credit Risk Liaison reviews accounts with repeated calls and the Analyst's decisions each week.

## Controls

- Only a Margin Supervisor can approve liquidation.
- Ballast records the time of each call, extension and sale.
- Daily reconciliation of the margin report to account equity.
- Monthly sample of liquidations checked by Compliance for fairness and for notice given.

## Exceptions and escalation

A deficiency affecting many accounts at once, or a large single account, is reported at once to the Head of Direct Investing and Credit Risk. Client complaints are handled under the *Complaint Handling Policy*.

## Records

Reports, call notices, call recordings, extension reasons and liquidation orders are retained in Ballast and Archive Bay under the *Records Management and Retention Policy*, for the securities books and records period.

## Service levels and measures

Calls issued before the market opens on the day the deficiency is found; percentage of calls met without sale; time from missed deadline to liquidation; complaints about margin actions.

## Related documents

*Juniper Direct Investing: Staff Operating Guide*; *Direct Investing: Unit Overview*; *Margin Requirement Calculation*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-03-10 | Report time 07:30 ET | Head of Direct Investing |
| 2.1 | 2026-03-09 | Client notification detail | Head of Direct Investing |
