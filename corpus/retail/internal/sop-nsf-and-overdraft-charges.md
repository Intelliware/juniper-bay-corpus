---
title: "NSF and Overdraft Charge Application"
id: sop-nsf-and-overdraft-charges
division: retail
classification: internal
doc_type: sop
owner: "Head of Everyday Banking and Deposits"
version: "2.1"
effective: 2026-03-12
review: 2027-03-12
summary: "How Tidewater decides to pay or return an item against insufficient funds, applies the NSF charge within the 2026 cap, refunds errors and tests compliance monthly."
systems: [tidewater]
products: [everyday-chequing, overdraft-protection, premium-chequing]
policies: [fair-treatment, complaint-handling-policy]
refers_to: [overdraft-and-nsf-charges, overdraft-and-nsf-charges-parameters]
related: [overdraft-protection-operating-guide, overdraft-protection-pricing-and-parameters, personal-fee-guide, sop-cheque-deposit-holds]
---

# NSF and Overdraft Charge Application

## Purpose

This procedure explains how an item presented against insufficient funds is paid or returned, which charges may be applied, how errors are refunded, and how the bank proves each month that its charges follow the federal rules in force since March 2026.

## Scope

Personal chequing accounts in Tidewater, with and without Overdraft Protection. It covers pre-authorized debits, cheques, bill payments and e-transfers returned for non-sufficient funds. Credit card returned payments are outside this SOP.

## Roles

| Role | Responsibility |
|---|---|
| Deposit Operations Analyst | Runs the overnight exception review and refunds |
| Account Services Team Lead | Approves refunds above analyst authority and sign-off on the monthly test |
| Head of Everyday Banking and Deposits | Receives the monthly test result |
| Compliance (Consumer Protection) | Reviews fee disclosures and exceptions |

## Trigger and frequency

Overnight posting in Tidewater each business day; the compliance test runs on the fifth business day of each month for the prior month.

## Procedure

1. **Overnight posting.** Tidewater orders presented items using the sequence in the *Overdraft and NSF Charges* method and compares each to the available balance, including any approved overdraft limit.
2. **Decide pay or return.** If an item fits within balance plus approved limit, Tidewater pays it. Otherwise it applies the pay/no-pay rule: items that exceed the limit are returned, except where the account holder's override rules, set in the parameter schedule, allow payment of small amounts.
3. **Check NSF eligibility.** The NSF charge may be applied only when an item is returned, may not exceed CAD 10, and is limited to one charge in any two business days per account. Tidewater suppresses the charge when the account is overdrawn by less than CAD 10.
4. **Post the charge.** Tidewater posts the NSF charge, coded to the returned item, and generates the client notice with the item, the reason and the charge.
5. **Apply overdraft interest.** For clients using Overdraft Protection, interest and the monthly fee follow the product terms, not the NSF rules, and are never double-charged on the same event.
6. **Review the exception report.** By 09:00 ET the Deposit Operations Analyst reviews charges posted that day that fall outside the expected pattern: second charges within two business days, charges under the de minimis amount, and charges on accounts with a hold or deposit in flight.
7. **Refund.** An analyst may refund a charge in error up to their authority; above it, the Account Services Team Lead approves. Record the reason code, and the refund posts the same business day.
8. **Run the monthly test.** The analyst extracts all NSF charges for the month, tests the three rules (cap, frequency, small overdraft), and records the number tested and failures.
9. **Remediate.** Any failed item is refunded within ten business days, and the cause is logged. A systemic fault is raised as an incident under the *Technology and Cyber Incident Management Standard*.
10. **Report.** The Team Lead signs the test and sends it to the Head of Everyday Banking and Deposits and Compliance by the tenth business day.

## Controls

- Charge amounts are set in Tidewater's fee table; a change requires change management and Compliance sign-off.
- Maker-checker on refunds above analyst authority.
- A client's fee refund may not exceed the amount actually charged.
- The monthly test covers the full population, not a sample.

## Exceptions and escalation

If the test shows any breach of the cap, Compliance is told the same day and the Head of Everyday Banking and Deposits decides on client communication. Client complaints about charges are handled as in *Complaint Handling* and are refunded when the charge broke a rule.

## Records

Test workpapers, exception reports and refund approvals are retained under the *Records Management and Retention Policy*.

## Service levels and measures

- Charge notices generated with every posted charge.
- Errors refunded the same business day when identified.
- Monthly test failures: target zero.

## Related documents

*Overdraft Protection: Pricing and Risk Parameters* (limits and auto-decline settings), *Personal Banking Fee Guide*, *Cheque Deposits and Funds Holds*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-11-03 | Added overdraft interest guard | Head of Everyday Banking and Deposits |
| 2.1 | 2026-03-12 | Rewritten for the CAD 10 NSF cap and monthly test | Head of Everyday Banking and Deposits |
