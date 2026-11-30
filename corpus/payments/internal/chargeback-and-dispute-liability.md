---
title: "Card Dispute and Chargeback Liability"
id: chargeback-and-dispute-liability
division: payments
classification: internal
doc_type: calculation-methodology
owner: "Head of Card Issuing Processing"
version: "2.2"
effective: 2026-04-15
review: 2027-04-15
summary: "How Juniper Bay works out dispute deadlines, provisional credit, who bears the liability for a disputed card transaction and the net loss or recovery once a chargeback has run its course."
systems: [cardinal, switchyard]
policies: [fraud-mgmt-policy]
refers_to: [chargeback-and-dispute-liability-parameters, sop-card-dispute-chargeback]
related: [chargeback-and-dispute-liability-parameters, sop-card-dispute-chargeback, credit-card-operating-guide, payments-card-issuing-processing-overview, fraud-mgmt-policy]
---

# Card Dispute and Chargeback Liability

## Purpose and scope

This methodology sets out the calculations behind a card dispute on a Juniper Bay credit or debit card: how long the issuer has to raise a chargeback, when the client receives a provisional credit, who ends up bearing the loss and how a closed case is measured. It applies to disputes processed in Cardinal and Switchyard for personal and business cards. Card Issuing Processing uses it to run the dispute queue, Retail card services uses it when it talks to clients, and Finance uses it to book dispute losses. The step-by-step process is in *Card Dispute, Chargeback and Representment*, and the amounts that trigger credit and write-off decisions are in a confidential schedule.

## Formula

```text
A. Client reporting window (public commitment)
   Client window ends = Statement date + 60 days

B. Network filing deadline (generic timelines of the card networks)
   Reference date  = the later of Transaction date and Expected delivery date
   Filing deadline = MIN( Reference date + 120 days , Transaction date + 18 months )
   Days left       = Filing deadline - Today

C. Provisional credit
   If the case is fraud-coded and Amount <= Fraud credit threshold: credit at intake
   Else if Amount <= Standard credit threshold: credit at intake
   Else credit after evidence review, within the review time

D. Liability allocation (disputed amount to the party that bears it)
   Authenticated sale, chip and PIN or issuer-approved authentication ->
       issuer bears fraud loss
   Card-not-present sale without authentication ->
       merchant bears fraud loss through the chargeback
   Merchant error, non-delivery, duplicate -> merchant bears the loss if the
       chargeback or representment succeeds; the issuer bears it if not

E. Case result
   Net result = Recovered from merchant - Provisional credit given
                - Fees paid to the card networks - Handling cost
   Recovery rate = Recovered / Provisional credit given (cases closed in the period)
   Write-off = Provisional credit given - Recovered, for amounts not recoverable
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Statement date | Date of the statement on which the transaction appeared | Date | Cardinal |
| Expected delivery date | Date the goods or service were due, where the dispute is non-delivery | Date | Client and merchant evidence |
| Fraud credit threshold | Largest fraud-coded amount credited at intake | CAD | Parameter schedule |
| Standard credit threshold | Largest other disputed amount credited at intake | CAD | Parameter schedule |
| Review time | Business days to complete evidence review before credit | Business days | Parameter schedule |
| Recovered | Amount returned by the acquirer after the chargeback and any arbitration | CAD | Cardinal, network settlement |

## Conventions

- **Calendar days:** the 60-day and 120-day windows count calendar days from the day after the reference date.
- **Zero-liability promise:** a client who reports an unauthorised transaction promptly and has kept the card and credentials secure is not charged for it. The promise holds even when the issuer later fails to recover from the merchant, and the loss is then a Juniper Bay loss, not the client's.
- **Provisional credit** is a temporary credit that does not stop interest or fee effects from being reversed if the claim fails. A failed claim reverses the credit with at least 5 business days' notice to the client, as published in the dispute service levels.
- **Disputes on small amounts:** where the cost to pursue a case exceeds the likely recovery, the case is closed as a goodwill or write-off decision by an authorised role, and no chargeback is filed.
- **Currency:** a foreign-currency dispute is measured at the CAD amount billed to the client, and recoveries are converted at the rate on the day the acquirer's credit arrives, so a small exchange difference can arise.
- **Rounding:** all amounts are held to the cent.

## Worked example

Illustrative values, not current parameters. A client disputes a card-not-present purchase of CAD 842.60 made on August 4, 2026 for goods that were due on August 25, 2026 and never arrived. The statement date is August 31, and the client calls on October 9.

1. Client window ends = August 31 + 60 days = October 30, 2026. October 9 is day 39, so the claim is in time.
2. Reference date = August 25 (the later date). Filing deadline = August 25 + 120 days = December 23, 2026. The cap, 18 months after August 4, 2026, is February 4, 2028, so the deadline is December 23. Days left on October 9 = 75.
3. With illustrative thresholds of CAD 500 at intake and a two-business-day review, the amount is above the intake threshold, so the credit follows evidence review.
4. The merchant does not defend the chargeback, and the acquirer returns CAD 842.60. Net result before handling cost = 842.60 - 842.60 - 0.00 = 0.00, and the recovery rate for the case is 100%.

If instead arbitration were lost on a CAD 1,250.00 case with an illustrative network fee of CAD 55.00, nothing would be recovered, the write-off would be CAD 1,250.00 and the net loss CAD 1,305.00.

## Parameters

The calibrated parameters are the intake credit thresholds for fraud-coded and other disputes, the evidence review time, the minimum amount for which a chargeback is filed, the write-off authority by role and the quarterly recovery-rate review trigger. Current values are in the *Card Dispute and Chargeback Liability: Parameter Schedule*. The public dispute commitments (raise within 60 days of the statement, no investigation fee, most disputes resolved within 30 days and all within 90) are stated in the product sheets.

## Controls and governance

The Head of Card Issuing Processing owns the method. Thresholds and write-off authority are approved by the Payments Risk Committee and reported under the *Fraud Risk Management Policy*. Fraud Operations and Card Issuing Processing reconcile Cardinal dispute balances to the general ledger each month, and a second reviewer checks every write-off above the team lead's authority. Team leads sample closed cases each week for deadline discipline, and Quality Assurance reports missed filing deadlines, which are the main source of avoidable loss.

## Regulatory basis

Dispute handling and liability follow the Bank Act and its cost of borrowing regulations, the Financial Consumer Protection Framework, the Canadian Code of Practice for Consumer Debit Card Services and the rules of the card networks. Complaints about dispute outcomes follow the Complaint Handling Policy.

## Related documents

*Card Dispute, Chargeback and Representment*, *Credit card (all personal cards): Staff Operating Guide*, *Card Issuing Processing: Unit Overview*, *Cardinal System Overview*.
