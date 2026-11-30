---
title: "Mortgage Underwriting: Income Verification and Debt Service Ratios"
id: sop-mortgage-underwriting-debt-service
division: retail
classification: internal
doc_type: sop
owner: "Head of Retail Credit Risk Strategy"
version: "3.0"
effective: 2026-02-02
review: 2027-02-02
summary: "How underwriters verify income by employment type, calculate GDS and TDS at the qualifying rate and route files as insured or uninsured."
systems: [pilot, bayline, bureau-gateway]
products: [fixed-mortgage, variable-mortgage]
policies: [residential-mortgage-underwriting, retail-credit-policy, kyc-standard]
refers_to: [mortgage-debt-service-qualification, mortgage-debt-service-qualification-parameters, mortgage-default-insurance-premium]
related: [sop-mortgage-rate-hold-and-commitment, sop-loan-to-income-monitoring, residential-mortgage-underwriting, fixed-mortgage-operating-guide]
---

# Mortgage Underwriting: Income Verification and Debt Service Ratios

## Purpose

This procedure sets out how a Mortgage Underwriter confirms what a borrower earns, calculates gross and total debt service ratios at the qualifying rate, and decides whether a file goes down the insured or uninsured route. It exists so that two underwriters given the same file reach the same answer.

## Scope

It covers purchase and refinance applications for individual borrowers in Bayline. Straight switches are handled in *Mortgage Renewal and Straight Switch*. Home equity line qualification follows the *Home Equity Line Interest and Readvanceable Limit* methodology.

## Roles

| Role | Responsibility |
|---|---|
| Mortgage Underwriter | Verifies income, runs the ratios, decides within delegated authority |
| Senior Underwriter | Reviews files outside standard policy and approves exceptions in range |
| Credit Risk Analyst, Retail Credit Risk Strategy | Samples decisions each month and reports findings |
| Head of Retail Credit Risk Strategy | Owns the procedure and approves any change to it |

## Trigger and frequency

A file arrives in the Bayline underwriting queue after the specialist submits the application. Queue items are worked oldest first.

## Before you start

Check the file has an authorized credit consent, identification recorded in Mariner KYC, and a purchase agreement or property details. The qualifying rate and the ratio limits are in *Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule*; the method is in *Mortgage Debt Service Ratios and Qualifying Rate*.

## Procedure

1. **Pull the bureau report.** The underwriter requests the credit report through Bureau Gateway from within Bayline. If the match to the applicant is partial, stop and return the file to the specialist for corrected identity details.
2. **Run the first decision.** Pilot returns a policy and score result into Bayline. A decline on a policy rule goes to step 12.
3. **Verify income by employment type.** Salaried: employment letter plus the most recent pay stub, cross-checked to deposits where the client banks with us. Commission or variable pay: two years of tax assessments and the averaged income. Self-employed: two years of Notices of Assessment and financial statements, using the lower of the two years unless the trend is rising. Rental: signed leases and the policy percentage. Pension and benefits: award letters.
4. **Record verified income.** Enter each source in Bayline with the document reference. Do not enter stated income that has not been verified.
5. **Enter obligations.** List every debt from the bureau and the application: cards, lines of credit, loans, leases, support payments. Use the treatment for each type from the debt service methodology.
6. **Enter property costs.** Property tax, heating allowance and, for condominiums, the fee share, using the figures in the methodology.
7. **Calculate GDS and TDS.** Bayline computes both ratios at the qualifying rate. The underwriter checks the result against the limits in the parameter schedule and records the outcome.
8. **Choose the route.** If the loan to value is above the uninsured ceiling the file must be insured. Calculate eligibility and premium as described in *Mortgage Default Insurance Eligibility and Premium*, add the premium to the loan and recalculate.
9. **Check the loan-to-income position.** For uninsured files, Bayline flags a loan above the monitored multiple of income; see *Loan-to-Income Limit Monitoring and Reporting*.
10. **Approve.** Within delegated authority the underwriter approves in Bayline and lists the conditions. Otherwise send the file to the Senior Underwriter.
11. **Communicate.** The specialist is notified in Bayline; the underwriter does not contact the client directly.
12. **Decline.** Record the specific reason codes; the specialist gives the client the decline reasons and the right to complain.

## Controls

- Every approval above the underwriter's authority carries a second signature in Bayline.
- Monthly quality sample by Retail Credit Risk Strategy; a file with an unsupported income entry is an error whatever the outcome.
- Calculation overrides in Bayline are logged and reported weekly.

## Exceptions and escalation

An exception is any file outside the ratio limits, the property type list or the document standard. The Senior Underwriter may approve exceptions in the range in the *Residential Mortgage Underwriting Policy: Limits and Delegated Authorities Schedule*; anything beyond goes to the Head of Retail Credit Risk Strategy within one business day. Suspected document tampering goes to Fraud Operations at once, with the file frozen.

## Records

Income documents, the ratio worksheet, bureau report reference and approval notes stay in Bayline as required by the *Records Management and Retention Policy*.

## Service levels and measures

Complete files are decided within one business day. Measures: first-pass approval rate, rework rate, exceptions per hundred files and sample error rate.

## Related documents

*Residential Mortgage Underwriting Policy*; *Mortgage Debt Service Ratios and Qualifying Rate* and its *Parameter Schedule*; *Mortgage Default Insurance Eligibility and Premium*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-06-23 | Self-employed income rule clarified | Head of Retail Credit Risk Strategy |
| 3.0 | 2026-02-02 | Added loan-to-income check at step 9 | Head of Retail Credit Risk Strategy |
