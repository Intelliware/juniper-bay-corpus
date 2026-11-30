---
title: "Cheque Deposits and Funds Holds"
id: sop-cheque-deposit-holds
division: retail
classification: internal
doc_type: sop
owner: "Head of Everyday Banking and Deposits"
version: "3.0"
effective: 2026-04-13
review: 2027-04-13
summary: "How staff and systems apply funds holds to cheque deposits by channel and amount, tell clients, release early and handle returned items."
systems: [teller-one, image-clearing, tidewater]
products: [everyday-chequing, everyday-savings]
policies: [fair-treatment, fraud-mgmt-policy]
refers_to: [funds-hold-determination, funds-hold-determination-parameters]
related: [personal-fee-guide, everyday-chequing-operating-guide, sop-payment-returns-and-unapplied-funds, sop-nsf-and-overdraft-charges]
---

# Cheque Deposits and Funds Holds

## Purpose

This procedure sets out how a hold is placed on a cheque deposit, how the client is told, who can release funds early, and what happens when a cheque is returned. It applies the Access to Funds Regulations and the bank's *Funds Hold Determination* method.

## Scope

Personal accounts receiving Canadian-dollar cheques drawn on a Canadian institution, deposited in a branch, at an ATM or through the mobile app via Cheque Image Exchange. Foreign and US-dollar cheques follow the currency-specific handling in the *US Dollar Account: Staff Operating Guide*. Government cheques, cash and electronic transfers carry no hold under this procedure.

## Roles

| Role | Responsibility |
|---|---|
| Teller or Personal Banking Advisor | Accepts the deposit, confirms the hold shown, gives the client the notice |
| Deposit Operations Analyst | Reviews the exception queue and processes returned items |
| Branch Manager | Approves early release or extended hold above the teller's authority |
| Deposit Fraud Analyst | Consulted on suspected cheque fraud |

## Trigger and frequency

Every cheque deposit, in real time. The exception queue is worked every business day from 08:30 ET, and returned items are processed on receipt.

## Before you start

Teller One for branch deposits, access to the Cheque Image Exchange exception queue and Tidewater account history. The parameter schedule is referenced by the system; staff do not apply the figures by hand.

## Procedure

1. **Accept the cheque.** The teller checks the date (not stale-dated, not post-dated beyond the deposit date), the payee, the endorsement and the amount in words and figures.
2. **Check for exceptions.** Teller One flags an account open under 90 days, a cheque with more than one endorsement, a cheque older than six months, and any item the client cannot explain. A flag sets the extended-hold path in step 6.
3. **Let the system place the hold.** For a standard item, Teller One or Cheque Image Exchange applies the hold from the matrix in the *Cheque Funds Hold Determination: Parameter Schedule*. In general, for an item of $1,500 or less the hold is four business days in person and five through other channels; above that amount seven and eight. Staff do not overtype the hold period.
4. **Release the immediate-access portion.** The first portion set by regulation is available at once when deposited with an employee, and the next business day by other channels.
5. **Give the notice.** The teller hands over, or the app displays, the hold notice with the amount held, the release date and the reason. The teller reads it aloud on request.
6. **Extended holds.** Where an exception applies, the teller calls the Deposit Operations Analyst. A hold longer than the standard period requires a documented reasonable-grounds reason and the Branch Manager's approval, and the client is told in writing the same day.
7. **Early release.** On a client request, the teller checks Tidewater for good standing and a drawee confirmation. The Branch Manager may release early up to their authority; larger items go to Deposit Operations.
8. **Work the queue.** The Deposit Operations Analyst reviews items in the image exception queue, rekeys unreadable amounts with a second person's verification and clears each by 15:00 ET.
9. **Handle a returned item.** On receipt of a return, Tidewater debits the account. The analyst sends the client a notice through Signal Flag and, if the debit overdraws the account, applies *NSF and Overdraft Charge Application*.

## Controls

- Hold periods are system-set; overrides generate a report reviewed weekly by the Head of Deposit Operations.
- Extended-hold approvals are logged with a reason code and sampled monthly by Compliance.
- Image rekey is maker-checker.

## Exceptions and escalation

Suspected counterfeit or altered cheques go to the Deposit Fraud Analyst before the deposit is accepted. If the client alleges an error in the hold period, the Branch Manager checks the matrix the same day; unresolved disputes become complaints under *Complaint Handling*.

## Records

Deposit images, hold notices, override reasons and returned-item notices are kept per the *Records Management and Retention Policy*.

## Service levels and measures

- Hold notices given for 100 percent of holds.
- Image exception queue cleared same day.
- Monthly override rate and complaints about holds.

## Related documents

*Funds Hold Determination*, *Personal Banking Fee Guide*, *NSF and Overdraft Charge Application*, *Payment Returns and Unapplied Funds*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-10-06 | Added mobile deposit hold path | Head of Everyday Banking and Deposits |
| 3.0 | 2026-04-13 | Reissued after Access to Funds updates | Head of Everyday Banking and Deposits |
