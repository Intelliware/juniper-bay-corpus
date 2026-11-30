---
title: "Personal Loan and Line of Credit Funding"
id: sop-personal-loan-funding
division: retail
classification: internal
doc_type: sop
owner: "Head of Personal Lending"
version: "2.5"
effective: 2026-06-01
review: 2027-06-01
summary: "The final checks, cost of borrowing disclosure, creditor insurance offer, funding and first payment set-up for an approved personal loan or line of credit."
systems: [keelson, pilot]
products: [personal-loan, personal-loc, creditor-loc]
policies: [retail-credit-policy, fair-treatment, kyc-standard]
refers_to: [personal-loan-amortization-and-apr, personal-loan-amortization-and-apr-parameters]
related: [personal-loan-operating-guide, personal-loan-pricing-and-parameters, personal-loc-operating-guide, sop-card-application-decisioning]
---

# Personal Loan and Line of Credit Funding

## Purpose

Funding is the point where a credit decision becomes money in a client's account. This procedure states what must be true before funds are released, how the cost of borrowing is disclosed, and how the first payment is set up so the loan starts correctly.

## Scope

Approved personal loans and personal lines of credit opened in branches, by phone or in Shorefront. Student lines of credit and auto loans have their own guides. Increases to an existing limit follow the credit limit procedures.

## Roles

| Role | Responsibility |
|---|---|
| Personal Banking Advisor | Presents the agreement and obtains the client's acceptance |
| Lending Operations Analyst | Performs the pre-funding check and releases funds |
| Retail Credit Underwriter | Resolves any condition on the Pilot decision |
| Insurance Licensed Advisor | Offers creditor insurance where licensed |

## Trigger

A Pilot approval for the product is recorded and the client has accepted the offer. The same-day cut-off for same-day funding is 16:00 ET.

## Procedure

1. **Confirm the decision.** The Lending Operations Analyst opens the application in Pilot and checks the decision is current (not older than the validity period in the *Retail Credit Policy*), the amount does not exceed the approved amount and every condition is satisfied.
2. **Re-check identity.** Confirm the identification evidence in Lighthouse is in date. A missing item returns the file to the advisor.
3. **Generate the disclosure.** Keelson produces the agreement and the cost of borrowing disclosure: the interest rate, the annual percentage rate calculated under the method in *Personal Loan Amortization and Annual Percentage Rate*, the payment, the total cost of borrowing and the prepayment terms. For a line of credit it produces the information box.
4. **Compare to the offer.** The analyst checks that the disclosed rate, term and payment match the Pilot decision. A mismatch is reported to the Underwriter and the funding is stopped.
5. **Present and explain.** The advisor gives the client the disclosure before acceptance, explains the total cost of borrowing and confirms there is no obligation to buy insurance.
6. **Offer creditor insurance.** The licensed advisor offers the optional insurance once, records acceptance or refusal, and does not add it to the loan without a signed or electronic consent.
7. **Obtain acceptance.** The client signs or accepts electronically. Keelson records the date, channel and the version of the agreement.
8. **Set up the first payment.** The advisor selects the payment date and frequency and captures the pre-authorized debit with the client's account details; Keelson verifies the account with a test file.
9. **Release funds.** The analyst, a second person verifying, releases the funds to the client's Tidewater account. For a payout to another creditor, the cheque or transfer is made payable as instructed in writing.
10. **Notify.** Signal Flag sends a funding confirmation. Keelson issues the first statement notice for a line of credit.
11. **Confirm in Pilot.** The analyst marks the application as funded so the booking appears in the daily portfolio.

## Controls

- Funds cannot be released unless the Keelson agreement version and the Pilot decision match.
- Second-person verification on every release over the authority set in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*.
- Daily reconciliation of funded amounts to Anchor.
- Monthly sample by Quality Assurance of disclosures against the decision.

## Exceptions and escalation

If the client changes the amount, the file goes back to Pilot for a new decision. If a condition cannot be met within five business days the Underwriter withdraws the approval and the client is told in writing. Suspected application fraud is referred to Fraud Operations before funding.

## Records

Agreements, disclosures, consent records and release approvals are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Funding within one business day of acceptance.
- Zero fundings with a disclosure that differs from the decision.
- Post-funding complaints about disclosure, reviewed quarterly.

## Related documents

*Personal loan: Staff Operating Guide*, *Personal loan: Pricing and Risk Parameters*, *Credit Card Application Decisioning*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-09-08 | Added line of credit information box | Head of Personal Lending |
| 2.5 | 2026-06-01 | Added funding cut-off and decision-match check | Head of Personal Lending |
