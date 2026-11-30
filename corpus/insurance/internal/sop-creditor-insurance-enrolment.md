---
title: "Creditor Insurance Enrolment and Premium Billing"
id: sop-creditor-insurance-enrolment
division: insurance
classification: internal
doc_type: sop
owner: "Head of Creditor Insurance"
version: "2.3"
effective: 2026-04-06
review: 2027-04-06
summary: "How creditor insurance is offered, eligibility questions asked, the enrolment feed processed and premiums billed, including the free-look refund."
systems: [creditor-link, keelson, mooring-servicing]
products: [creditor-mortgage, creditor-loc, card-balance-protection]
policies: [insurance-distribution, fair-treatment, privacy-policy]
refers_to: [creditor-insurance-premium, creditor-insurance-premium-parameters]
related: [insurance-creditor-insurance-procedure, creditor-mortgage-operating-guide, creditor-mortgage-pricing-and-parameters, ccir-guidance-compliance-mapping, sop-creditor-insurance-cancellation-refund]
---

# Creditor Insurance Enrolment and Premium Billing

## Purpose

Creditor insurance is optional, and the customer must understand what they are buying, be eligible for it and be charged the right premium for as long as the loan lasts. This procedure covers the offer, the eligibility questions, the enrolment feed into Creditor Link and the monthly premium billing.

## Scope

Mortgage Protection Insurance, Loan and Line Protection and Card Balance Protection, offered with loans and mortgages serviced in Mooring Servicing and Keelson, and card accounts in the card platform. Group employer plans are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Lending Representative (branch, contact centre, mortgage specialist) | Makes the offer and records the customer's choice |
| Creditor Insurance Servicing Agent | Resolves enrolment rejects, answers customer questions |
| Premium Billing Analyst | Runs and reconciles monthly premium billing |
| Insurance Distribution Compliance Officer | Reviews scripts, sampling and monitoring |
| Head of Creditor Insurance | Owns the procedure |

## Trigger and frequency

A loan, mortgage or card application, and any later addition of cover. The enrolment feed runs nightly and premium billing runs on the monthly cycle.

## Before you start

The current offer script and plain-language guide approved by Insurance Distribution Compliance, the eligibility rules for each product (such as maximum entry age) and the premium calculation described in *Creditor Insurance Premium Calculation*.

## Procedure

1. **Give the offer.** The Lending Representative offers cover only after credit approval is communicated, so it is clear that the decision to lend does not depend on it. The offer states that cover is optional, what it costs, what it covers, the main limits and that it can be cancelled.
2. **Give the documents.** The customer receives the guide and certificate summary, and the representative confirms the customer has had time to read them.
3. **Ask the eligibility questions.** The representative asks the health and employment questions on the declaration for the product, as the questions are worded in the script and without comment on likely answers. Answers are keyed into the origination system, not paraphrased.
4. **Handle a refer.** If the amount is above the level that can be accepted on the declaration alone, or the answers need underwriting, the application is routed to Underwriting. Limits are in the pricing and risk parameters for each product, and the customer is told the cover starts only on acceptance.
5. **Record consent.** The customer's choice is recorded: accept, decline or defer. A decline is recorded as a decline, not as no answer. Verbal consent is recorded in the call system, and written or electronic consent is stored with the application.
6. **Send the enrolment feed.** Each night the loan system sends a feed of accepted customers to Creditor Link with the loan details, the insured amount, the coverage type and the premium basis. Creditor Link validates each record.
7. **Work rejects.** Rejected records go to the Servicing Agent's queue the next morning. The agent corrects the data, or contacts the representative, and resubmits within two business days. Customers without a confirmed enrolment must not be billed.
8. **Issue the certificate.** Once Creditor Link confirms enrolment, the certificate is sent to the customer, which also starts the free-look period stated on the certificate.
9. **Bill premiums.** On the monthly cycle, the loan system calculates premium per the product rule on the balance, and Creditor Link receives the billing feed. For card products the premium is charged on the statement. The Billing Analyst reconciles billed premium to the feed totals and to the insurer's premium ledger.
10. **Handle the free-look cancellation.** If the customer cancels within the free-look period, the premium paid is refunded in full and cover is ended as of the start date. See *Creditor Insurance Cancellation and Premium Refunds* for the refund steps.
11. **Monitor.** The Billing Analyst reports each month the rejected records, accounts billed without enrolment and enrolments without billing, with a count and root cause.

## Controls

- Enrolment is blocked when the customer is above the maximum entry age for the product.
- Billing is blocked for any account without a confirmed enrolment record.
- Monthly sample of recorded offers by Insurance Distribution Compliance, covering scripting, consent and pressure.
- Reconciliation between the loan systems, Creditor Link and the insurer's ledger each month.

## Exceptions and escalation

A material feed failure, an escalation trigger set by the Insurance Risk and Conduct Committee for rejected records, or any customer billed after discharge is escalated to the Head of Creditor Insurance and Insurance Distribution Compliance the same day.

## Records

Offers, declarations, consents, feed logs and billing reconciliations are retained in Creditor Link and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Reject queue cleared within two business days; customers billed without enrolment (target zero); sampled offers meeting the script standard; customer complaints on creditor insurance per 10,000 in-force policies.

## Related documents

*Creditor Insurance: Unit Overview*; *Mortgage Protection Insurance: Staff Operating Guide*; *Meeting CCIR and CISRO Guidance on Conduct of Insurance Business and Fair Treatment of Customers: Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-04-07 | Added consent recording rule | Head of Creditor Insurance |
| 2.3 | 2026-04-06 | Billing without enrolment block | Head of Creditor Insurance |
