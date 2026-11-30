---
title: "Pre-Authorized Debit Disputes and Reimbursement"
id: sop-pad-disputes
division: payments
classification: internal
doc_type: sop
owner: "Head of EFT and Clearing"
version: "1.6"
effective: 2026-03-02
review: 2027-03-02
summary: "How EFT and Clearing handles payer declarations on pre-authorized debits, reimburses within the payment association rules and claims back from payee banks."
systems: [acss-gateway, tidewater]
policies: [complaint-handling-policy]
refers_to: [sop-eft-file-processing]
related: [eft-operating-guide, payments-eft-and-clearing-overview, payments-canada-rules-compliance-mapping, complaint-handling-policy]
---

# Pre-Authorized Debit Disputes and Reimbursement

## Purpose

When a client says a pre-authorized debit (PAD) should not have been taken from their account, this procedure tells staff how to take the claim, how to decide whether to reimburse, and how to recover the money from the bank that sponsored the debit. It reflects the payment association rules on PADs, which give payers a right to reimbursement when the debit was not authorized or did not follow its terms.

## Scope

PADs drawn on Juniper Bay Bank accounts and exchanged through ACSS Gateway. Claims against Juniper Bay's own business clients as originators are covered in the second half of the procedure. Cheques, card payments and Real-Time Rail payments are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Contact-centre or branch representative | Takes the declaration and gives the client the case number |
| PAD disputes analyst | Reviews the claim, reimburses, raises the claim against the payee bank |
| PAD disputes team lead | Approves exceptions and handles late claims |
| Originator relationship manager | Contacts Juniper Bay originators subject to a claim |
| Head of EFT and Clearing | Owns the procedure |

## Trigger and frequency

A payer reports an unexpected, unauthorized or incorrect debit. Cases are worked in the order received, every business day.

## Before you start

You need access to Tidewater transaction history, the PAD claims queue and ACSS Gateway claim messages. Know the payer's account type, because the reimbursement window differs for personal and business accounts.

## Procedure

1. **Take the declaration.** The representative records the payer's statement, the debit date and amount, and the reason: no authorization, an agreement that was cancelled, or an amount that differed from the agreement. The payer signs the declaration electronically.
2. **Check the window.** For a personal account the payer has 90 days from the debit date to declare an unauthorized PAD under the payment association rules. For a business account the window is much shorter: 10 business days from the debit date. A claim outside the window is still logged, and the team lead decides how to treat it.
3. **Reimburse.** If the declaration is complete and within the window, the analyst reimburses the account in Tidewater and marks the PAD as reimbursed. Reimbursement does not wait for the payee bank to answer.
4. **Raise the claim.** The analyst sends the claim through ACSS Gateway to the payee's financial institution with the signed declaration. The payee institution must respond within the period set in the rules; the analyst diarizes it.
5. **Handle the response.** If the payee bank accepts, the funds are returned through settlement and the analyst matches them to the case. If it contests, the analyst reviews the evidence of authorization and either accepts it, in which case the team lead approves an exception for the payer's loss under the complaint policy, or escalates.
6. **Contact the originator.** For a Juniper Bay originator, the relationship manager is told of the claim; claims also feed the originator's return-rate monitoring in *EFT File Processing and ACSS Exchange*.
7. **Tell the payer.** Confirm the outcome in writing, and give the complaints route if the payer disagrees.

## Controls

A second person reviews every reimbursement outside the standard reasons; the declaration is mandatory for every reimbursement; a weekly report lists claims awaiting payee bank response past the due date.

## Exceptions and escalation

Suspicion of fraud by the payer or an organised pattern across payers goes to Fraud Operations. A disputed claim where the payer's loss would be absorbed goes to the Head of EFT and Clearing. Any complaint from a vulnerable client follows the *Complaint Handling Policy*.

## Records

Declarations, claim messages and decisions are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Reimbursement the business day after a complete declaration; claims sent to the payee bank the same day; claims waiting beyond the response period reported weekly.

## Related documents

*Electronic funds transfer (EFT): Staff Operating Guide*, *EFT File Processing and ACSS Exchange*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.5 | 2025-08-18 | Business account window added | Head of EFT and Clearing |
| 1.6 | 2026-03-02 | Weekly overdue claim report | Head of EFT and Clearing |
