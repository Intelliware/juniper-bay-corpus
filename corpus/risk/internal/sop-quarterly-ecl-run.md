---
title: "Quarterly Expected Credit Loss Run and Overlay Approval"
id: sop-quarterly-ecl-run
division: risk
classification: internal
doc_type: sop
owner: "Head of Retail Credit Risk"
version: "4.1"
effective: 2026-08-17
review: 2027-08-17
summary: "How Risk and Finance run the quarterly expected credit loss calculation, review the results, approve post-model overlays and post the allowance."
systems: [ifrs9-engine, tributary, anchor]
policies: [credit-risk-policy, accounting-policy-manual, model-risk-policy]
refers_to: [ifrs9-expected-credit-loss, ifrs9-expected-credit-loss-parameters]
related: [sop-macro-scenario-generation, sop-month-end-close, sop-model-validation, credit-risk-policy, risk-retail-credit-risk-procedure]
---

# Quarterly Expected Credit Loss Run and Overlay Approval

## Purpose

This procedure sets out how the bank produces its quarterly allowance for credit losses under IFRS 9, from the approved macroeconomic scenarios to the journal posted in Anchor. It makes sure the allowance is calculated on complete data, reviewed by people independent of the run, and approved before it enters the financial statements.

## Scope

In scope: all loans, undrawn commitments, financial guarantees and debt securities at amortized cost or fair value through other comprehensive income, in every consolidated entity. Out of scope: the design of the models (see *IFRS 9 Expected Credit Loss Calculation*) and the generation of scenarios (see *Macroeconomic Scenario Generation*).

## Roles

| Role | Responsibility |
|---|---|
| ECL run owner (Retail Credit Risk) | Runs the staging and production calculations in Provision and signs the run log |
| Wholesale Credit Risk analyst | Reviews wholesale stage migrations and individually assessed Stage 3 files |
| Data steward (Finance Data Office) | Delivers and reconciles the exposure snapshot from Tributary |
| Head of Retail Credit Risk | Accountable for the run and the overlay proposal |
| Head of Financial Reporting | Reviews the allowance and posts the entry |
| Model Risk Management | Reviews any model change or override since the last quarter |
| Allowance Committee | Joint Finance and Risk forum that approves the allowance and overlays |

## Trigger and frequency

The run happens every fiscal quarter, starting at working day 2 after quarter end, and completes in time for the allowance to be locked before the general ledger hard close. An out-of-cycle run is permitted at month end when the Chief Risk Officer asks for one.

## Before you start

The run owner confirms that the scenario set and weights were approved under the scenario procedure, that Provision shows the current model versions listed in the Model Registry, and that the data steward has published the exposure snapshot.

## Procedure

1. The data steward loads the month-end exposure snapshot into Tributary and reconciles balances and commitments to the Anchor trial balance. Differences are explained or corrected before release.
2. The run owner imports the approved scenarios and weights into Provision and records the scenario approval reference in the run log.
3. The run owner executes the staging run. Provision assigns Stage 1, 2 or 3 using the significant increase in credit risk tests and the days past due backstops.
4. The run owner reviews the stage migration report. Any account that moved by more than one stage, and every manual stage override, is listed with a reason.
5. The Wholesale Credit Risk analyst confirms the stage of every watch-listed borrower and updates the individually assessed allowance for Stage 3 files, supported by the workout officer's cash flow assessment.
6. The run owner executes the full calculation. Provision produces expected credit loss by portfolio, stage and scenario.
7. The run owner compares results with the prior quarter and with the independent benchmark model. Movements outside the investigation tolerance in the *IFRS 9 Expected Credit Loss Calculation: Parameter Schedule* are explained in writing.
8. The Head of Retail Credit Risk and the Wholesale Credit Risk lead propose post-model overlays for risks the models do not capture. Each proposal states the risk, method of quantification, the portfolios affected and an expiry date.
9. Model Risk Management reviews each overlay for method and for double counting with the models.
10. The Allowance Committee reviews results, overlays and the sensitivity to scenario weights, and approves or amends the allowance. Decisions are minuted.
11. The Head of Financial Reporting posts the approved allowance to Anchor as a manual journal under the *Manual Journal Entry Preparation and Approval* procedure.
12. The run owner freezes the run in Provision, archives inputs and outputs, and tells Finance that the allowance is final.

## Controls

- Exposure snapshot reconciles to the ledger before the run (preventive, automated report, signed by the data steward).
- Every manual stage override and overlay has a second approver outside the team that proposed it.
- Run frozen and archived after approval; changes after freezing need a new run number.
- Overlay inventory reviewed each quarter for release or renewal.

## Exceptions and escalation

If the snapshot cannot be reconciled by working day 3, the run owner escalates to the Head of Retail Credit Risk and the Head of Financial Reporting, who decide whether to run on an adjusted snapshot. A late model fault goes to the Model Risk Committee chair the same day. A disagreement over an overlay between Risk and Finance goes to the Chief Risk Officer and the Chief Financial Officer.

## Records

Run logs, reconciliations, overlay papers and minutes are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Allowance locked before the hard close; no unexplained movement over tolerance; overlay count and age reported to the Enterprise Risk Committee.

## Related documents

*IFRS 9 Expected Credit Loss Calculation*; *IFRS 9 Expected Credit Loss Calculation: Parameter Schedule*; *Macroeconomic Scenario Generation*; *Model Validation and Approval*; *Month-End and Quarter-End Close*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 4.0 | 2026-02-02 | Added overlay expiry dates | Chief Risk Officer |
| 4.1 | 2026-08-17 | Provision replaced the spreadsheet staging step | Head of Retail Credit Risk |
