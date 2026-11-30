---
title: "Early-Stage Collections Contact"
id: sop-collections-early-stage
division: retail
classification: internal
doc_type: sop
owner: "Head of Collections and Recoveries"
version: "3.1"
effective: 2026-04-27
review: 2027-04-27
summary: "How Collections assigns treatment to accounts one to 59 days past due, contacts clients within permitted hours, records promises to pay and handles vulnerable clients."
systems: [salvage, chorus, notify]
products: [credit-card, personal-loan, personal-loc, overdraft-protection]
policies: [fair-treatment, privacy-policy, complaint-handling-policy]
refers_to: [collections-roll-rate-and-treatment, collections-roll-rate-and-treatment-parameters]
related: [sop-hardship-arrangements, retail-collections-and-recoveries-procedure, hardship-programme-operating-guide, sop-vulnerable-client-and-financial-abuse]
---

# Early-Stage Collections Contact

## Purpose

Most past-due clients want to catch up and need a prompt, respectful contact. This procedure explains how early-stage delinquent accounts are assigned a treatment, how collectors contact clients, how a promise to pay is recorded, and how a vulnerable client is handled differently.

## Scope

Retail credit cards, personal loans, lines of credit and overdraft balances from one to 59 days past due. Accounts at 60 or more days, hardship arrangements and agency placements are covered by *Financial Hardship Arrangements* and *Charge-Off and Collection Agency Placement*. Mortgages are managed by Mortgage Servicing.

## Roles

| Role | Responsibility |
|---|---|
| Collections Agent | Contacts clients, negotiates promises to pay, records outcomes in Salvage |
| Collections Team Lead | Monitors queues, approves exceptions, reviews recorded calls |
| Strategy Analyst | Maintains treatment assignment rules under the *Collections Roll Rate and Treatment* method |
| Vulnerable Client Team | Receives referrals for clients showing vulnerability indicators |

## Trigger and frequency

Salvage loads delinquent accounts nightly. Treatment assignment runs by 05:30 ET and queues are available to agents at 08:00 ET.

## Procedure

1. **Assign treatment.** Salvage assigns each account to a queue by days past due, balance and risk segment, using the rules set by the Strategy Analyst. The current treatment settings are in the *Collections Roll Rates and Treatment Strategy: Parameter Schedule*.
2. **Send the reminder.** For the first missed payment, Signal Flag sends an SMS or email reminder before any call, where the client has given consent.
3. **Open the account.** The agent opens the account in Salvage and reads the notes, previous promises, any flagged vulnerability and any open complaint. An open complaint suspends outbound contact until the Team Lead releases it.
4. **Observe contact rules.** Call only between 08:00 and 21:00 on weekdays and 09:00 and 17:00 on Saturdays, local time of the client, never on Sundays or statutory holidays, and not more than the daily and weekly attempts limit set in the parameter schedule. Chorus enforces these windows in the dialler.
5. **Verify identity.** Confirm you are speaking to the account holder using two identifiers before stating the debt. Never disclose to anyone else.
6. **Explain and listen.** State the amount past due, the date and the effect of missing further payments. Ask why the payment was missed.
7. **Agree a resolution.** Obtain a payment in full, a partial payment now, or a promise to pay by a date within the allowed period. Record the amount, date and method in Salvage.
8. **Offer help.** If the client cannot pay, explain the hardship options and transfer the case under *Financial Hardship Arrangements*. Do not promise a particular outcome.
9. **Send confirmation.** Salvage generates a confirmation of the promise to pay through Signal Flag the same day.
10. **Follow up.** If a promise is broken, the account returns to the queue the next business day with the broken-promise flag, and the agent makes one further contact before it escalates.

## Vulnerable clients

If the client discloses illness, bereavement, job loss, language difficulty, or shows signs of confusion, the agent flags the account in Salvage, stops collection activity for the call, and refers to the Vulnerable Client Team within one business day. Do not press for a promise.

## Controls

- Chorus records every outbound call; the Team Lead reviews at least five calls per agent each month.
- Dialler windows and attempt caps are system-set and cannot be overridden by agents.
- Scripts are approved by Compliance and may not threaten legal action not intended or possible.
- A second person approves any extension of a promise beyond the standard period.

## Exceptions and escalation

A client who requests no contact in writing is moved to written communication only. A complaint is passed to Compliance within one business day. A suspected fraud or identity theft ends collection and goes to Fraud Operations.

## Records

Call recordings, notes, promises and letters are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- 100 percent of accounts worked on the day they enter a queue.
- Promise-to-pay keep rate and cure rate by queue, reported weekly.
- Complaints per thousand accounts contacted.

## Related documents

*Financial Hardship Arrangements*, *Collections and Recoveries: External Collection Agency Placement and Recall Procedure*, *Vulnerable Clients and Suspected Financial Abuse*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.0 | 2025-10-20 | Added vulnerable client referral | Head of Collections and Recoveries |
| 3.1 | 2026-04-27 | Clarified complaint suspension | Head of Collections and Recoveries |
