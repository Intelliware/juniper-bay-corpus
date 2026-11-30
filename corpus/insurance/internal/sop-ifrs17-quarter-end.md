---
title: "IFRS 17 Quarter-End Measurement and CSM Roll-Forward"
id: sop-ifrs17-quarter-end
division: insurance
classification: internal
doc_type: sop
owner: "Head of Actuarial and Appointed Actuary"
version: "2.0"
effective: 2026-09-07
review: 2027-09-07
summary: "How the quarterly IFRS 17 close runs: data cut-off, assumption locks, model runs in Soundings, review of the CSM roll-forward, journal posting to Anchor and sign-off."
systems: [actuarial-engine, anchor]
policies: [accounting-policy-manual, model-risk-policy]
refers_to: [ifrs17-measurement, ifrs17-measurement-parameters]
related: [insurance-actuarial-and-appointed-actuary-procedure, ifrs-17-sustainment-and-automation-charter, sop-reinsurance-bordereau, sop-month-end-close]
---

# IFRS 17 Quarter-End Measurement and CSM Roll-Forward

## Purpose

Each quarter the insurer must measure its insurance contract liabilities and recognise profit as service is provided. This procedure describes the close step by step: freezing data, locking assumptions, running the models, reviewing the movement in the contractual service margin and posting the results to the ledger with the right sign-offs.

## Scope

All insurance and reinsurance contract groups measured by Juniper Bay Insurance under IFRS 17, on the general model and the premium allocation approach, with the Soundings models and the Anchor ledger. The monthly bank-wide close is in *Month-End and Quarter-End Close*.

## Roles

| Role | Responsibility |
|---|---|
| Valuation Actuary | Runs the models, prepares the movement analysis |
| Data Steward, Actuarial | Owns cut-off data, reconciliations and the data quality log |
| Reviewing Actuary | Independent review of results and assumptions |
| Insurance Finance Controller | Posts journals, reconciles to Anchor, prepares disclosures |
| Appointed Actuary | Signs off policy liabilities and the actuarial opinion |
| Head of Actuarial and Appointed Actuary | Owns the procedure and the quarterly timetable |

## Trigger and frequency

Quarter end of each fiscal quarter (January 31, April 30, July 31 and October 31). The Actuarial close calendar lists dates for each step, set before quarter end so that the group's financial reporting deadline is met.

## Before you start

The approved assumption set, the model version recorded in the Model Registry, the close calendar, and the methods in *IFRS 17 Insurance Contract Measurement* and the calibrated settings in its parameter schedule.

## Procedure

1. **Cut off the data.** On the first working day after quarter end the Data Steward freezes policy, premium, claims and expense data from Lifeline, ClaimsDesk and Creditor Link, and records the cut-off time in Soundings.
2. **Reconcile the data.** The Steward reconciles policy counts, in-force amounts, premiums and paid claims to Lifeline and Anchor. Breaks are explained or corrected before models run; unresolved items are logged with an estimated effect.
3. **Lock assumptions.** The Valuation Actuary applies the assumption set approved in the quarterly assumption review: mortality, morbidity, lapse, expenses and the discount curve at the quarter-end date. Any change is signed by the Reviewing Actuary and the Appointed Actuary before the lock.
4. **Group the contracts.** Soundings assigns contracts to portfolios, annual cohorts and profitability groups. Groups that are onerous are flagged.
5. **Run the models.** The Valuation Actuary runs the fulfilment cash flow model, the risk adjustment and the premium allocation liabilities, and saves the run with its inputs.
6. **Check the run.** Standard control checks compare the opening and closing movement, run-to-run differences and the results of the test portfolios. A check outside its tolerance stops the process for investigation.
7. **Roll forward the CSM.** For each group Soundings computes the closing contractual service margin: opening balance, new business, interest accreted at the locked-in rate, changes in estimates relating to future service and the release based on coverage units. The Valuation Actuary prepares the movement table.
8. **Review the movements.** The Reviewing Actuary examines the CSM roll-forward, the experience variances, the loss component for onerous groups and the analysis of change, and records questions. The Valuation Actuary answers each one in writing.
9. **Prepare the journals.** The Insurance Finance Controller turns Soundings output into journal entries for insurance revenue, insurance service expense, finance income or expense and balance sheet movements, and loads them to Anchor through the standard interface.
10. **Post and reconcile.** After a second approver checks the journals, they are posted. The Controller reconciles the ledger to the Soundings balances and records any difference.
11. **Sign off.** The Appointed Actuary reviews the results and the movement analysis, and signs the quarterly actuarial certificate. The Insurance Finance Controller signs the financial certification, and the Head of Actuarial reports the close and any open issues to the Insurance Risk and Conduct Committee.

## Controls

- Assumption lock cannot be changed after the model run without a new run number.
- Maker-checker on assumption changes, journals and the movement table.
- Reconciliation of ledger to model output with zero unexplained difference above a threshold.
- Model changes follow the Model Risk Management Policy and are logged in the Model Registry.

## Exceptions and escalation

A late data feed, a failed control check or a restatement of a prior quarter is escalated to the Head of Actuarial and Appointed Actuary at once, and to the Chief Financial Officer's office if it threatens the reporting deadline.

## Records

Run packages, assumption approvals, movement tables, journals and certificates are retained in Soundings and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Close completed by the target date in the calendar; unresolved data breaks at sign-off; run reruns per quarter; adjustments after sign-off.

## Related documents

*Actuarial and Appointed Actuary: Unit Overview*; *IFRS 17 Sustainment and Automation: Programme Charter*; *Reinsurance Bordereau and Settlement*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-09-08 | Added run control checks | Head of Actuarial and Appointed Actuary |
| 2.0 | 2026-09-07 | Assumption lock sign-off | Head of Actuarial and Appointed Actuary |
