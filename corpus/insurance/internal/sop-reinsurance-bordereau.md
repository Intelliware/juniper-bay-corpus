---
title: "Reinsurance Bordereau and Settlement"
id: sop-reinsurance-bordereau
division: insurance
classification: internal
doc_type: sop
owner: "Head of Actuarial and Appointed Actuary"
version: "1.4"
effective: 2026-03-16
review: 2027-03-16
summary: "How the monthly ceded premium and claims bordereau is produced, reconciled with the reinsurer, settled and disputes resolved."
systems: [lifeline, anchor]
policies: [accounting-policy-manual, third-party-risk-policy]
related: [insurance-actuarial-and-appointed-actuary-procedure, sop-ifrs17-quarter-end, sop-medical-underwriting, term-life-pricing-and-parameters]
---

# Reinsurance Bordereau and Settlement

## Purpose

Juniper Bay Insurance cedes part of its risk to reinsurers, and each month it must tell them what it has ceded and claimed and settle the balance. This procedure shows how the bordereau is produced from policy data, checked against the treaty terms, agreed with the reinsurer and settled in cash.

## Scope

Ceded term life and health business under the current reinsurance treaties, with policy data in Lifeline and ledger entries in Anchor. Facultative cessions that are individually placed are listed in the same bordereau but follow the underwriting referral in *Life and Health Medical Underwriting*.

## Roles

| Role | Responsibility |
|---|---|
| Reinsurance Analyst | Produces and reconciles the bordereau |
| Senior Reinsurance Analyst | Reviews, agrees with the reinsurer, handles disputes |
| Claims Reinsurance Coordinator | Prepares claim recoveries and supporting claim files |
| Insurance Finance Controller | Records balances and settles in Anchor |
| Treasury Operations | Executes the settlement payment or receipt |
| Head of Actuarial and Appointed Actuary | Owns the procedure; manages the reinsurer relationship |

## Trigger and frequency

Monthly, with the bordereau produced after the month-end policy cut-off and sent to each reinsurer by the treaty reporting date. Settlement follows the treaty settlement terms, normally quarterly in cash with monthly accounts.

## Before you start

The treaty terms in the treaty register (quota share percentages, retention, rates, commission, experience refund terms), the policy extract in Lifeline and the claim extract from ClaimsDesk.

## Procedure

1. **Extract the data.** After month-end cut-off the Reinsurance Analyst runs the extract in Lifeline for in-force ceded policies: policy number, issue date, face amount, ceded amount, premium rate, status and changes in the month.
2. **Apply the treaty.** The Analyst applies the treaty rules to the extract: ceded share, premium rates by age and class, and the reinsurance commission. New business, terminations, lapses and increases are shown as movements.
3. **Reconcile the data.** The Analyst reconciles the extract to Lifeline in-force totals and to the prior month's closing position. Differences are corrected or listed with an explanation.
4. **Prepare the claims section.** The Claims Reinsurance Coordinator lists claims paid in the month in which the reinsurer share applies, with dates, amounts and the supporting evidence for claims above the notification limit in the treaty.
5. **Review.** The Senior Analyst reviews the bordereau for completeness, unusual movements and treaty compliance, and signs it.
6. **Send.** The Senior Analyst sends the bordereau to each reinsurer by the secure transfer, and logs the date and time. The reinsurer is asked to confirm receipt.
7. **Reconcile with the reinsurer.** The reinsurer returns its account. The Analyst compares line by line, investigates differences, and agrees the net balance of premium, commission and claims recoveries.
8. **Record in the ledger.** The Insurance Finance Controller books the agreed net balance in Anchor: ceded premium, commission income, recoverable on claims and the balance due to or from the reinsurer.
9. **Settle.** Treasury Operations makes or receives the payment on the settlement date in the treaty, using the instructions on file, after a second approver confirms the amount agreed with the account.
10. **Handle disputes.** If a difference is unresolved after thirty days, the Senior Analyst sends a written query to the reinsurer with the evidence. Disputed items are separately recorded, and the undisputed part is settled on time. Disputes older than ninety days go to the Head of Actuarial and Appointed Actuary.
11. **Report.** Each quarter the Controller and the Senior Analyst report to the Insurance Risk and Conduct Committee the balances, disputes, reinsurer credit quality and any treaty breaches.

## Controls

- Bordereau is reconciled to policy and ledger totals before sending.
- Maker-checker on the bordereau, the ledger entry and the payment.
- Payment instructions for reinsurers are changed only through the third-party change process with call-back.
- Quarterly independent test of the treaty rules applied by Actuarial Quality Assurance.

## Exceptions and escalation

Late reporting under a treaty, a recoverable not paid within terms, a downgrade of a reinsurer or a failure to settle is escalated to the Head of Actuarial and Appointed Actuary the same day, and considered under the *Third-Party Risk Management Policy*.

## Records

Extracts, bordereaux, reinsurer accounts, dispute correspondence and payment approvals are retained in Lifeline and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Bordereau sent by the treaty date; unreconciled differences at quarter end; disputes older than sixty days; recoverables overdue.

## Related documents

*Actuarial and Appointed Actuary: Unit Overview*; *IFRS 17 Quarter-End Measurement and CSM Roll-Forward*; *Term Life Insurance: Pricing and Risk Parameters*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.3 | 2025-03-17 | Dispute ageing rule | Head of Actuarial and Appointed Actuary |
| 1.4 | 2026-03-16 | Call-back for instruction changes | Head of Actuarial and Appointed Actuary |
