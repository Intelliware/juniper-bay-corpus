---
title: "Expected Credit Loss Allowance Review: Operating Procedure"
id: finance-accounting-policy-procedure
division: finance
classification: internal
doc_type: procedure
owner: "Head of Accounting Policy"
version: "2.0"
effective: 2026-03-23
review: 2027-03-23
summary: "The quarterly steps, owners, controls and records for reviewing the IFRS 9 expected credit loss allowance produced by the Provision engine."
systems: [ifrs9-engine, riskrate, tributary, anchor, ledgerline]
policies: [accounting-policy-manual, model-risk-policy, disclosure-policy]
committees: [disclosure-committee, model-committee, erc]
related: [finance-accounting-policy-overview, ifrs-compliance-mapping, accounting-policy-manual, disclosure-committee-terms-of-reference, finance-financial-reporting-procedure]
---

# Expected Credit Loss Allowance Review: Operating Procedure

## Purpose and scope

This procedure describes how Accounting Policy reviews, approves and records the allowance for credit losses calculated under IFRS 9 each quarter. It covers loans, commitments and other financial assets within scope of the standard. The calculation is run in Provision by Data and Analytics; Risk Management supplies the model inputs; Financial Reporting posts the result in Anchor. Parameters such as scenario weights and overlay amounts are recorded in the allowance review pack and in the minutes of the Disclosure Committee and are confidential.

## Roles

| Role | Responsibility |
|---|---|
| Head of Accounting Policy | Owns the review and approves the methodology and judgments |
| Credit Loss Methodology team | Prepares the review pack and challenges inputs |
| Data and Analytics (Provision) | Runs the calculation and maintains the engine |
| Wholesale and Retail Credit Risk | Provide risk parameters, scenarios and credit views |
| Model Risk Management | Validates the models and reports limitations |
| Financial Reporting | Posts the entry and discloses the allowance |
| Chief Risk Officer, Chief Financial Officer | Joint approval of significant overlays |

## Steps

1. **Confirm the run plan.** Ten business days before quarter end, the team and Data and Analytics confirm the run schedule, including model versions, data cut-off and any parameter changes approved since last quarter.
2. **Approve scenarios.** The Chief Economist's macroeconomic scenarios and their weights are proposed by Risk Management, reviewed by the Credit Loss Methodology team and approved at the Enterprise Risk Committee.
3. **Run Provision.** After the ledger cut-off, Provision runs staging and measurement on the full portfolio. Data and Analytics reports completeness checks: record counts reconciled to Anchor sub-ledgers, no missing exposure segments, no failed model calls.
4. **Review staging.** The team reviews movements between stages, including significant increase in credit risk triggers, and samples files from each portfolio against the criteria.
5. **Review model performance.** Model Risk Management provides any limitation notices. Where a model is known to be under- or over-stating risk, the team proposes a post-model adjustment.
6. **Propose overlays.** Post-model adjustments (overlays) are documented with their rationale, the portfolio affected, the method for sizing and the expected timing of release.
7. **Approve.** The Head of Accounting Policy approves the allowance, and the Chief Risk Officer and the Chief Financial Officer approve overlays above the threshold in the *Accounting Policy Manual*.
8. **Post.** Financial Reporting posts the entry to Anchor. The posting is reconciled to the Provision output.
9. **Disclose.** The pack goes to the Disclosure Committee and, with the earnings release, to the Audit Committee of the Board. Supporting analysis is provided to the external auditor.

## Controls

- **Completeness reconciliation** of Provision input to the ledger every quarter.
- **Change control:** any model, parameter or code change in Provision follows the *Technology Change Management Standard* and is documented for Model Risk Management.
- **Segregation:** the team that runs Provision does not approve the allowance.
- **Back-testing** of staging and loss outcomes annually, reported to the Model Risk Committee.

## Records

The review pack, scenario approvals, overlay papers and approvals are retained for the period required by the *Records Management and Retention Policy*. Evidence for each quarter is available to Internal Audit and the external auditor.
