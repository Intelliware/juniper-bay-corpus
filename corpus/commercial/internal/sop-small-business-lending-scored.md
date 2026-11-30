---
title: "Small Business Scored Lending"
id: sop-small-business-lending-scored
division: commercial
classification: internal
doc_type: sop
owner: "Head of Small Business Banking"
version: "1.7"
effective: 2026-02-23
review: 2027-02-23
summary: "How small business loan applications under the scored threshold are decided, verified and booked, including owner guarantees and programme eligibility."
systems: [pilot, fathom]
policies: [credit-risk-policy, retail-credit-policy]
refers_to: [retail-application-scorecard, retail-application-scorecard-parameters]
related: [small-business-loan-operating-guide, small-business-loan-pricing-and-parameters, commercial-small-business-banking-procedure, sop-csbfp-loan-administration]
---

# Small Business Scored Lending

## Purpose

Most small business loans are decided by a score, not a committee. This procedure explains how an application is entered, scored in Pilot, verified, guaranteed and booked, and when it must leave the automated path and go to an adjudicator in Fathom.

## Scope

Loans and lines to small business clients whose total credit with the bank is under the scored threshold in the *Small Business Loan: Pricing and Risk Parameters*. Requests above it go through *Commercial Credit Application and Adjudication*.

## Roles

| Role | Responsibility |
|---|---|
| Small Business Advisor | Takes the application, verifies documents, explains the decision |
| Small Business Credit Underwriter | Works the refer queue and overrides |
| Small Business Operations | Registers security, books the loan, funds |
| Head of Small Business Banking | Owns the procedure, receives override and exception reporting |

## Trigger and frequency

A client application at a branch, by phone or digitally. The decision engine runs in real time; the refer queue is worked daily.

## Before you start

The client's Know Your Client record in Mariner KYC, consent to a credit check on the business and on each guarantor, and the client's identification and incorporation documents.

## Procedure

1. **Capture.** The Advisor enters the application in Pilot: business details, purpose, requested amount, ownership and each owner or guarantor.
2. **Run the decision.** Pilot obtains bureau data through the Bureau Gateway and returns a decision band under the *Retail Application Scorecard and Credit Limit Assignment* method. Cut-offs are in the *Retail Application Scorecard and Credit Limit Assignment: Parameter Schedule*.
3. **Approve band.** For an approve decision the Advisor verifies the documents Pilot lists: identity, business registration, proof of address and, where required, bank statements or tax assessments. The decision stands only if verification agrees with what was entered.
4. **Refer band.** For a refer the application is placed in the Small Business Credit Underwriter's queue in Pilot. The underwriter reviews cash flow, bureau detail and explanations and may approve, vary the amount or decline.
5. **Decline band.** The Advisor tells the client the decision and offers the reason categories permitted by policy, and the route to a review. A decline is never reversed by the Advisor.
6. **Override.** An underwriter who overrides the score records the reason in Pilot. Overrides are limited to the authority in the *Small Business Loan: Pricing and Risk Parameters* and are reported monthly.
7. **Guarantees.** Where the borrower is a corporation, a personal guarantee from each owner holding the stated minimum share is taken. Each guarantor receives independent legal advice information and signs before funding. Guarantees on loans under the Canada Small Business Financing Program are limited as described in *Canada Small Business Financing Program Loans*.
8. **Programme eligibility.** The Advisor checks eligibility for the federal programme loan; if the loan qualifies and the client agrees, the file moves to the programme procedure.
9. **Book and register.** Small Business Operations books the loan in Fathom, registers a PPSA security interest through Sextant where security is taken, and issues disclosures and the loan agreement.
10. **Fund.** Funds are advanced after signed agreements and conditions are on file. Operations issues the welcome communication.

## Controls

- No loan is funded where the verified information differs from the scored information in a way that would change the band.
- Underwriters cannot approve their own overrides; a second review applies above a set amount.
- Monthly review of a sample of approvals for verification quality.
- Pilot model monitoring is reported under the Model Risk Management Policy.

## Exceptions and escalation

Fraud indicators (inconsistent identity, altered statements) are referred to Fraud Operations at once. A client complaint about a decision is handled under the *Complaint Handling Policy*.

## Records

Applications, bureau responses, verification evidence, overrides and agreements are retained in Pilot, Fathom and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Instant decisions for the approve band; refer queue cleared within one business day; override rate within tolerance; verification failures per hundred loans.

## Related documents

*Small Business Loan: Staff Operating Guide*; *Small Business Banking: Unit Overview*; *Canada Small Business Financing Program Loans*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.6 | 2025-02-24 | Added programme eligibility check | Head of Small Business Banking |
| 1.7 | 2026-02-23 | Guarantor advice wording | Head of Small Business Banking |
