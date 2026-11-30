---
title: "Personal Lending: Personal Loan Funding and Post-Approval Verification Procedure"
id: retail-personal-lending-procedure
division: retail
classification: internal
doc_type: procedure
owner: "Head of Personal Lending"
version: "2.2"
effective: 2026-05-04
review: 2027-05-04
summary: "How Lending Operations verifies documents and income after approval, funds a personal loan and records the outcome."
systems: [pilot, keelson, tidewater, lighthouse, bureau-gateway]
products: [personal-loan, personal-loc, creditor-loc]
policies: [retail-credit-policy, kyc-standard, fair-treatment]
related: [retail-personal-lending-overview, keelson-system-overview, pilot-system-overview, retail-retail-credit-risk-strategy-procedure, kyc-standard]
---

# Personal Lending: Personal Loan Funding and Post-Approval Verification Procedure

## Purpose and scope

This procedure covers what Lending Operations does between an approval from Pilot (or from Retail Credit Underwriting on referral) and the disbursement of a personal loan or the opening of a personal line of credit. It makes sure the conditions of the approval are met, that the client has agreed to the terms and that funds reach the right account. It does not cover credit decisions, which are made under the *Retail Credit Decisioning Policy* (Confidential).

## Roles

| Role | Responsibility |
|---|---|
| Lending Operations Analyst | Verifies documents, prepares disbursement |
| Lending Operations Team Lead | Second review of high-risk files and exceptions |
| Retail Credit Underwriter | Reviews any change after approval |
| Branch Advisor or Contact Centre Agent | Collects documents from the client |
| Lending Operations Manager | Owns the daily control sign-off |

## Steps

1. **Receive the approved file.** An approved file arrives in the Lending Operations queue with its conditions, such as income verification, identity confirmation or a required payout of another debt.
2. **Check identity.** Confirm identity evidence in the file meets the *Know Your Client Standard*. If a digital identity check was done, confirm the result is attached; if not, require in-person verification.
3. **Verify income and documents.** Compare documents to the application. Material differences between stated and verified income send the file back to Pilot for a re-decision. Do not alter the application to make it fit.
4. **Check consent and disclosures.** Confirm the signed or digitally accepted agreement, the cost of borrowing disclosure and any optional insurance elections. Optional protection must be an explicit client choice and not pre-selected.
5. **Check payouts.** If the approval requires a payout of another credit product, confirm the payee details by an independent callback or a verified document.
6. **Set up the account.** Create the loan or line in Keelson with the approved amount, rate and payment schedule. Link the deposit account in Tidewater for funding and payments.
7. **Second review.** A team lead reviews files flagged for review: first-time borrowers at the top of an approved limit, files with manual overrides, and files with changes after approval.
8. **Disburse.** Release funds. Keelson posts the disbursement and the ledger entry flows to Anchor.
9. **Welcome and confirm.** Send the welcome message and the payment schedule. Record the outcome in Lighthouse.

## Controls

- Segregation of duties: the person who prepares a disbursement is not the person who approves a flagged file.
- A daily reconciliation of approved, funded and cancelled applications.
- Monthly sampling by Lending Performance of funded files against conditions.
- Any suspected fraud or identity irregularity is referred to Fraud Operations, and unusual activity follows the AML escalation path.

## Records

Verification evidence, conditions and approvals are kept in the loan file under the *Records Management and Retention Policy*.
