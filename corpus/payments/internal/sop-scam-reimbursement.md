---
title: "Authorized Push Payment Scam Claims"
id: sop-scam-reimbursement
division: payments
classification: internal
doc_type: sop
owner: "Head of Fraud Operations"
version: "1.2"
effective: 2026-08-17
review: 2027-08-17
summary: "How Fraud Operations takes a scam claim from a client who authorized the payment, assesses the client's care, decides on reimbursement, treats vulnerable clients and recovers funds."
systems: [beacon, current, lighthouse]
policies: [fraud-mgmt-policy, fair-treatment, complaint-handling-policy]
refers_to: [sop-mule-account-investigation, fraud-mgmt-policy-limits-schedule]
related: [fraud-awareness, payments-fraud-operations-procedure, fraud-mgmt-policy, fair-treatment, sop-wire-recall-and-investigation]
---

# Authorized Push Payment Scam Claims

## Purpose

An authorized push payment scam happens when a client is deceived into sending a payment themselves: a fake invoice, a romance or investment scam, or a caller pretending to be the bank. Because the client authorized the payment, it is not unauthorized fraud, but Juniper Bay still has duties to treat the client fairly, to try to recover the funds and to decide whether to reimburse. This procedure gives the steps and the principles.

## Scope

Wires, EFT, e-transfers and Real-Time Rail payments sent by personal and small-business clients. Unauthorized transactions (account takeover, stolen cards) follow *Fraud Case Investigation and Client Contact Procedure*.

## Roles

| Role | Responsibility |
|---|---|
| Contact-centre agent | Takes the first report, stops further payments, opens the claim |
| Scam claims analyst | Investigates, assesses care and recommends the outcome |
| Scam claims team lead | Approves outcomes within delegated authority |
| Vulnerable client specialist | Supports clients who may be vulnerable |
| Head of Fraud Operations | Owns the procedure; approves outcomes above team lead authority |

## Trigger and frequency

A client reports that they have sent money to a scammer. Claims are acknowledged the same business day.

## Before you start

You need the Beacon case, the payment record in Current and the client's Lighthouse profile, including any flag for vulnerability or accessibility needs. Check that the report is made in a secure channel.

## Procedure

1. **Stop the bleeding.** The agent asks whether other payments are scheduled or the client is still in contact with the scammer. Cancel pending payments in Current and ask the client to stop contact.
2. **Open the claim.** Create a Beacon case with the payment details, a short description in the client's own words and the date the client realised. Tell the client how long a decision will take.
3. **Start recovery at once.** Send a recall or return request to the receiving institution the same day; for Real-Time Rail payments use the mistaken-payment return request process and tell the client that recovery is not assured.
4. **Look for mule activity.** If the receiving account is at Juniper Bay Bank, refer it straight away to the mule detection analyst under *Money Mule Account Detection and Exit*.
5. **Assess care.** The analyst reviews the warnings shown, whether the payee was new, whether the client was coached, and the client's usual behaviour. The principles are in the *Fraud Risk Management Policy*.
6. **Check for vulnerability.** If the client is elderly, ill, bereaved or otherwise at a disadvantage, the specialist joins the case. The *Fair Treatment of Customers and Vulnerable Clients Policy* requires that vulnerability be considered in every decision.
7. **Decide.** The analyst recommends full, partial or no reimbursement with reasons. The team lead approves within the delegated authority in the schedule named in *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*; larger amounts go to the Head of Fraud Operations.
8. **Tell the client.** Phone first, then confirm in writing. Explain the decision, what the bank recovered and how to complain. Do not blame the client.
9. **Recover and close.** Record recoveries from the receiving institution when they arrive and credit the client where agreed. Tag the scam type so Fraud Strategy and Analytics can improve warnings.

## Controls

No analyst may approve an outcome on a claim they investigated. Partial or declined outcomes on vulnerable clients get a second review. A monthly sample of decisions is reviewed by Fraud Operations quality assurance.

## Exceptions and escalation

Claims that suggest a pattern, an insider, or a client who may be complicit go to the senior investigator and the AML Officer. A claim not concluded in the time set in the schedule goes to the Head of Fraud Operations.

## Records

Claim files, recall messages and decision letters are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Acknowledgement the same business day, recall sent the same day, decision inside the investigation time limit, reimbursement rate, recoveries as a share of losses, complaints upheld.

## Related documents

*Protect Yourself from Fraud and Scams*, *Payment Fraud Alert Triage*, *Wire Recalls, Returns and Investigations*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.1 | 2026-03-09 | Added vulnerability step | Head of Fraud Operations |
| 1.2 | 2026-08-17 | Added mule referral | Head of Fraud Operations |
