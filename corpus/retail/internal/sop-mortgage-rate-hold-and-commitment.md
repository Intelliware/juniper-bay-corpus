---
title: "Mortgage Rate Hold, Commitment and Funding"
id: sop-mortgage-rate-hold-and-commitment
division: retail
classification: internal
doc_type: sop
owner: "Head of Mortgages and Home Equity"
version: "2.1"
effective: 2026-03-16
review: 2027-03-16
summary: "How mortgage staff take an approved application through rate hold, commitment letter, conditions, solicitor instructions, interest adjustment and funding release."
systems: [bayline, mooring-servicing, lighthouse]
products: [fixed-mortgage, variable-mortgage]
policies: [residential-mortgage-underwriting, retail-credit-policy]
refers_to: [mortgage-payment-calculation, mortgage-payment-calculation-parameters]
related: [fixed-mortgage-operating-guide, fixed-mortgage-pricing-and-parameters, sop-mortgage-underwriting-debt-service, sop-mortgage-renewal-and-switch]
---

# Mortgage Rate Hold, Commitment and Funding

## Purpose

This procedure tells mortgage staff how to move an approved mortgage application from rate hold to funded loan in Bayline and Mooring Servicing, with every condition met, the client's rate protected for the right period and the funds released to the right solicitor on the right day.

## Scope

In scope: new purchase, refinance and transfer-in mortgages originated through branches, mobile mortgage specialists and the Mortgage Fulfilment Centre. Out of scope: underwriting decisions (see *Mortgage Underwriting: Income Verification and Debt Service Ratios*), renewals (see *Mortgage Renewal and Straight Switch*) and home equity line advances.

## Roles

| Role | Responsibility |
|---|---|
| Mortgage Specialist | Takes the application, sets the rate hold, issues the commitment for signature |
| Mortgage Underwriter | Approves the file and the conditions list |
| Fulfilment Analyst | Clears conditions, instructs the solicitor, prepares the funding request |
| Fulfilment Team Lead | Second review of every funding request |
| Mortgage Funding Officer | Releases funds in Mooring Servicing |
| Head of Mortgage Fulfilment | Approves exceptions to hold and funding timelines |

## Trigger and frequency

The procedure starts when an application reaches approved status in Bayline. Funding requests are processed each business day; the cut-off for same-day release is 14:00 ET.

## Before you start

You need Bayline access at your role level, read access to Lighthouse for the client's contact record, and the current rate sheet. Rate hold length and any extension rules are set in *Fixed-Rate Mortgage: Pricing and Risk Parameters*; do not quote them from memory.

## Procedure

1. **Set the rate hold.** On approval the Mortgage Specialist selects the product and term in Bayline. Bayline stamps the hold start date and the expiry date from the product table. Confirm the expiry date with the client.
2. **Issue the commitment.** The specialist generates the commitment letter from Bayline. It states the rate, term, payment frequency, payment amount (calculated as set out in *Fixed-Rate Mortgage Payment Calculation*), prepayment privileges and the conditions. The client signs electronically or in branch.
3. **Check the signature.** The Fulfilment Analyst confirms the signed commitment is returned inside the hold period. If not, go to Exceptions.
4. **Clear conditions.** The analyst tracks each condition in Bayline: appraisal, proof of down payment, employment letter, insurance binder, sale agreement. The Underwriter marks each satisfied condition. No funding request may be started with an open condition.
5. **Instruct the solicitor.** Once conditions are clear, the analyst sends the solicitor instruction package through Bayline, naming the registered owner, charge amount, term, rate and required security.
6. **Confirm the closing date.** The solicitor confirms the closing date. The analyst records it and checks that it falls inside the hold period.
7. **Calculate the interest adjustment.** The analyst confirms the interest adjustment amount for the days between funding and the first regular payment period, using the Bayline calculation. The client's first payment date is recorded in Mooring Servicing.
8. **Prepare the funding request.** The analyst completes the funding checklist: solicitor undertaking received, registration confirmation, title insurance, tax holdback if any, payee account verified.
9. **Second review.** The Fulfilment Team Lead reviews the checklist against the file and approves or returns it.
10. **Release funds.** The Mortgage Funding Officer releases the advance in Mooring Servicing to the solicitor's trust account and records the confirmation reference.
11. **Boarding and welcome.** Mooring Servicing boards the loan overnight. The specialist logs the funded date in Lighthouse and the client receives the welcome notice.

## Controls

- Maker-checker on every funding request: analyst prepares, Team Lead reviews, Funding Officer releases. The three roles must be different people.
- Bayline blocks the funding action while any condition is open or the hold has lapsed.
- The payee account on the solicitor's trust account is verified by call-back to a number held on file, never one supplied in the request.
- A daily reconciliation of releases to Bayline funded loans is signed by the Team Lead.

## Exceptions and escalation

- **Hold expired before signature:** the specialist re-prices at the current rate sheet unless the Head of Mortgage Fulfilment approves an extension in writing. Escalate the same day.
- **Closing moved beyond the hold:** same route; the client is told before any change.
- **Late condition:** the Underwriter decides whether to waive or hold. A waiver needs a reason code in Bayline.
- **Payee mismatch:** stop, do not release, and refer to Fraud Operations immediately.

## Records

The signed commitment, condition evidence, solicitor package and funding checklist are kept in Bayline for the term of the loan plus the period in the *Records Management and Retention Policy*.

## Service levels and measures

Commitment letters are issued within one business day of approval. Conditions are reviewed within one business day of receipt. Funds are released the day of closing when the request is complete by 14:00 ET. Measures reported monthly: holds that lapse, funding errors and same-day release rate.

## Related documents

*Fixed-Rate Mortgage: Staff Operating Guide*; *Fixed-Rate Mortgage: Pricing and Risk Parameters*; *Fixed-Rate Mortgage Payment Calculation* and its *Parameter Schedule*; *Residential Mortgage Underwriting Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-09-08 | Added payee call-back control | Head of Mortgages and Home Equity |
| 2.1 | 2026-03-16 | Funding cut-off moved to 14:00 ET | Head of Mortgages and Home Equity |
