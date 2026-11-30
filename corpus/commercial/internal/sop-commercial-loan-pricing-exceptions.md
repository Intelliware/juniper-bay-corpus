---
title: "Commercial Loan Pricing and Pricing Exceptions"
id: sop-commercial-loan-pricing-exceptions
division: commercial
classification: internal
doc_type: sop
owner: "Head of Commercial Banking (mid-market)"
version: "1.5"
effective: 2026-04-13
review: 2027-04-13
summary: "How Relationship Directors price a commercial loan in the pricing model, and how pricing below the return hurdle is approved and reported."
systems: [fathom]
policies: [credit-risk-policy, ftp-policy]
refers_to: [commercial-loan-pricing, commercial-loan-pricing-parameters]
related: [sop-commercial-credit-application, commercial-term-loan-operating-guide, commercial-commercial-banking-mid-market-procedure, economic-capital-and-raroc]
---

# Commercial Loan Pricing and Pricing Exceptions

## Purpose

Pricing must pay for funding, expected loss, capital and operating cost with a return the bank can accept. This procedure shows how a loan is priced, what to do when the client's ask produces a return below the hurdle, and how exceptions are approved and reported.

## Scope

New and renewing commercial loans and lines priced in the Fathom pricing tool. Small business scored loans use a fixed grid and are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Relationship Director | Runs the model, proposes pricing |
| Pricing Analyst | Maintains model inputs, reviews exceptions, prepares the quarterly report |
| Credit Adjudicator | Confirms the pricing assumptions with the credit approval |
| Regional Head, Commercial Banking | First-level exception approval |
| Head of Commercial Banking (mid-market) | Approves larger exceptions and receives the report |

## Trigger and frequency

Every new credit request and every renewal with a pricing change. The exception report is produced each quarter.

## Before you start

The final rating from RiskRate, the facility structure (limit, expected utilisation, tenor, security), the cross-sell relationship summary and the current matched-term funding curve published by Treasury and loaded into Fathom.

## Procedure

1. **Open the pricing tool.** The Relationship Director opens the pricing screen from the credit request in Fathom.
2. **Check the inputs.** The rating, limit, utilisation and security class are brought in automatically. The Director confirms them and enters fees, expected deposit balances and other relationship revenue.
3. **Run the model.** The model combines the funding cost, expected loss, capital charge, operating cost and target margin as described in *Commercial Loan Risk-Based Pricing* and shows the required rate and the return on allocated capital.
4. **Compare to the hurdle.** The tool compares the return with the hurdle in the *Commercial Loan Risk-Based Pricing: Parameter Schedule*, and with the floor spread in the relevant product's pricing and risk parameters schedule.
5. **If the return is at or above the hurdle,** the Director attaches the output to the credit memo and offers the client the proposed pricing.
6. **If the return is below the hurdle,** the Director first tests structural fixes: fees, a deposit commitment, collateral, tenor or the limit. Re-run the model after each change.
7. **Request an exception.** If the shortfall remains, the Director submits a pricing exception in Fathom, stating the gap in return, the strategic reason (relationship, cross-sell, competitive) and what is given up. An exception that depends on future business is conditional on that business being booked.
8. **Approve at the right level.** The exception goes to the approver set by exposure and size of shortfall in the pricing parameter schedule. The Credit Adjudicator confirms that the credit assumptions have not been bent to make the return work.
9. **Record.** The approved pricing is locked in the credit approval. Fathom prevents a rate below the approved rate being keyed at booking.
10. **Review the exception.** The Pricing Analyst sets a review date, typically the next annual review, when the actual return is compared to the expected.

## Controls

- Rating and security inputs are locked once the credit approval is signed.
- Exception approvers cannot be in the originating chain.
- The model is validated under the Model Risk Management Policy; changes to its formulas follow the change process.
- The quarterly exception report is reviewed by the Commercial Credit Forum.

## Exceptions and escalation

An exception that is the third for the same client within twelve months, or that depends on assumed business not yet in hand, goes to the Head of Commercial Banking (mid-market).

## Records

Model output, exception requests and approvals are stored with the credit file in Fathom under the *Records Management and Retention Policy*.

## Service levels and measures

Exceptions decided within two business days of submission; share of new volume priced below the hurdle; number of exceptions with unrealised cross-sell at review.

## Related documents

*Commercial Credit Application and Adjudication*; *Commercial Term Loan: Staff Operating Guide*; *Economic Capital and Risk-Adjusted Return*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2025-04-14 | Added conditional exceptions | Head of Commercial Banking (mid-market) |
| 1.5 | 2026-04-13 | Quarterly report to Credit Forum | Head of Commercial Banking (mid-market) |
