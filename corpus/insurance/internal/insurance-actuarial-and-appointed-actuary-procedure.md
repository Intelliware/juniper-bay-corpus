---
title: "Actuarial and Appointed Actuary: Quarterly IFRS 17 Close and Reserve Review Procedure"
id: insurance-actuarial-and-appointed-actuary-procedure
division: insurance
classification: internal
doc_type: procedure
owner: "Head of Actuarial and Appointed Actuary"
version: "2.3"
effective: 2026-08-31
review: 2027-08-31
summary: "How Actuarial runs the quarterly valuation in Soundings, reconciles to the ledger, reviews reserves and hands results to Finance for IFRS 17 reporting."
systems: [actuarial-engine, lifeline, anchor, ledgerline]
policies: [accounting-policy-manual, model-risk-policy, data-governance-policy]
refers_to: [ifrs-17-sustainment-and-automation-charter]
related: [insurance-actuarial-and-appointed-actuary-overview, actuarial-engine-system-overview, ifrs-17-sustainment-and-automation-charter, ifrs-compliance-mapping]
---

# Actuarial and Appointed Actuary: Quarterly IFRS 17 Close and Reserve Review Procedure

## Purpose

This procedure describes how the Valuation and Reserving and IFRS 17 Reporting teams complete the quarterly close for Juniper Bay Insurance. It sets the order of steps, the checks at each stage and who signs off. The target close timeline and the programme that improves it are in *IFRS 17 Sustainment and Automation: Programme Charter* and its confidential status report.

## Roles

| Role | Responsibility |
|---|---|
| Valuation analyst | Prepares data, runs Soundings, investigates variances |
| IFRS 17 reporting analyst | Builds the measurement results, roll-forwards and disclosures |
| Valuation team lead | Reviews the run and approves the data and assumptions used |
| Finance (Financial Reporting) | Receives journals, consolidates, prepares the financial statements |
| Head of Actuarial and Appointed Actuary | Reviews reserve adequacy and signs off |
| Model Risk Management | Validates model changes before use |

## Steps

1. **Freeze policy data.** On the first working day after quarter-end, Lifeline produces the policy and claims extract. The analyst checks record counts and totals against Lifeline control reports and ClaimsDesk open-claim reports.
2. **Load and validate.** Load into Soundings. Data-quality rules flag missing fields, unusual ages and orphaned claims. Exceptions are corrected at source where possible.
3. **Check assumptions.** Confirm the assumption set is the one approved for the quarter, including discount curves supplied by Finance. Any change since last quarter requires evidence of approval.
4. **Run the valuation.** Run best-estimate cash flows, risk adjustment and the contractual service margin by group of contracts. The run log is saved.
5. **Reconcile.** Reconcile Soundings output to Anchor postings. Differences above the set tolerance must be explained or corrected before journals are released.
6. **Analyse movement.** Prepare the movement analysis: new business, experience variances, assumption changes, unwind and release. The team lead reviews the narrative against expectation.
7. **Reserve review.** The Appointed Actuary reviews reserve adequacy, particularly in travel medical and health and dental, where short-tail experience can move quickly.
8. **Release journals.** After sign-off, journals are released to Anchor and results published to Ledgerline for regulatory reporting.
9. **Disclosure support.** Provide the IFRS 17 disclosure tables to Financial Reporting. Questions from the Disclosure Committee are answered by the reporting analyst.
10. **Close out.** File the close pack, variance explanations and approvals. Log lessons learned and defects to the programme backlog.

## Controls

- Every manual adjustment needs a reason, a second reviewer and is logged.
- Model changes may be used only after validation by Model Risk Management, in line with the Model Risk Management Policy.
- Access to Soundings is limited and recertified annually.
- The close pack is retained under the Records Management and Retention Policy.

## Escalation

If a data feed fails or a control cannot be completed, notify the Head of Actuarial and Appointed Actuary and the Financial Reporting lead the same day. The close date does not move without their joint agreement.
