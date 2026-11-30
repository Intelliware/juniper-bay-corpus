---
title: "Loan-to-Income Limit Monitoring and Reporting"
id: sop-loan-to-income-monitoring
division: retail
classification: internal
doc_type: sop
owner: "Head of Retail Credit Risk Strategy"
version: "1.3"
effective: 2026-02-23
review: 2027-02-23
summary: "How Retail Credit Risk Strategy measures the share of new uninsured mortgage originations above 4.5 times income each quarter, forecasts it, applies pipeline controls and reports to OSFI."
systems: [pilot, tributary]
policies: [residential-mortgage-underwriting, regulatory-compliance-mgmt, data-governance-policy]
refers_to: [mortgage-debt-service-qualification, mortgage-debt-service-qualification-parameters]
related: [sop-mortgage-underwriting-debt-service, residential-mortgage-underwriting, retail-retail-credit-risk-strategy-procedure, mortgage-origination-modernization-charter]
---

# Loan-to-Income Limit Monitoring and Reporting

## Purpose

OSFI has asked each federally regulated lender to limit the share of new uninsured residential mortgages whose loan-to-income (LTI) ratio is above 4.5 times. This procedure describes how Juniper Bay measures that share, keeps within its internal limit, and reports it each quarter.

## Scope

New uninsured mortgage originations, including readvanceable mortgage originations, measured over each fiscal quarter. LTI uses all loans secured on the property, whoever holds them. Insured mortgages, renewals, straight switches and pure amortization extensions are excluded. The internal limit and the early-warning level are set in the *Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Retail Credit Risk Analyst | Builds the quarterly dataset, runs the measurement, drafts the report |
| Retail Credit Risk Strategy Manager | Reviews the result, owns the pipeline controls |
| Data Steward (Tributary) | Certifies the origination dataset and the income field |
| Head of Retail Credit Risk Strategy | Approves the report and decides on tightening |
| Chief Risk Officer office (Regulatory Reporting) | Files the return with OSFI |
| Head of Mortgages and Home Equity | Informed of pipeline actions and responsible for sales response |

## Trigger and frequency

The measurement runs at each quarter end, with a mid-quarter forecast at weeks 5 and 9 of each quarter. A weekly pipeline check runs every Monday.

## Before you start

Access to the origination tables in Tributary, the Pilot decision records, and the certified income definitions in the underwriting policy. The same income used in the debt service calculation must be used for LTI.

## Procedure

1. **Freeze the dataset.** The analyst takes a snapshot of funded and committed uninsured originations from Tributary on the first business day after quarter end. The Data Steward confirms completeness against Mooring Servicing and Bayline funding records within two business days.
2. **Calculate LTI.** For each loan, divide total secured debt on the property by gross annual qualifying income, as recorded in Pilot, applying the exclusions listed in Scope.
3. **Flag the over-threshold loans.** Count loans above 4.5 times and compute their share by number and by dollar value.
4. **Test data quality.** Check for missing income, zero or implausible incomes, and loans with an amount outside the program. Resolve with the originating team and rerun if more than a handful of records change.
5. **Compare to the internal limit.** The manager compares the share against the internal limit and the early-warning level in the parameter schedule and writes a short commentary on the drivers: broker versus branch, region, borrower type.
6. **Forecast the quarter.** At weeks 5 and 9, extrapolate the share using the approved pipeline in Bayline and the typical fallout rate, and report the likely end-of-quarter outcome.
7. **Apply pipeline controls.** If the forecast is above the early-warning level, the manager recommends controls to the Head of Retail Credit Risk Strategy, such as a lower cap on LTI exceptions, a referral to Retail Credit Underwriting for every file above 4.5 times, or a pause on a sales campaign.
8. **Approve and file.** The Head approves the quarterly report. Regulatory Reporting files the return with OSFI on time and keeps the confirmation.
9. **Report internally.** Present the result to the Credit Committee at its next meeting, and to the Retail Pricing Committee when pricing is a lever.

## Controls

- Dataset snapshot is immutable and tied to a run identifier.
- A second analyst independently recalculates a sample of loans before approval.
- Changes to income definitions or exclusions need approval of the Head of Retail Credit Risk Strategy and a note in the report.
- The weekly pipeline check is automated, and an alert goes to the manager when the running share goes above the early-warning level.

## Exceptions and escalation

A breach of the internal limit is escalated the same day to the Head of Retail Credit Risk Strategy and within one business day to the Chief Risk Officer. A data error that changes the result needs a restated report and notice to Regulatory Reporting. Disagreement between Risk and Mortgages about a pipeline control goes to the Credit Committee chair.

## Records

Datasets, calculations, commentary, approvals and OSFI filings are kept under the *Records Management and Retention Policy*, with model-like calculations stored in Tributary under change control.

## Service levels and measures

- Dataset certified within two business days of quarter end.
- Report approved at least five business days before the filing deadline.
- Number of weekly alerts and time to act.

## Related documents

*Mortgage Underwriting: Income Verification and Debt Service Ratios*; *Mortgage Debt Service Ratios and Qualifying Rate* (methodology and parameter schedule); *Residential Mortgage Underwriting Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-02-03 | First issue | Head of Retail Credit Risk Strategy |
| 1.2 | 2025-11-03 | Added week-5 and week-9 forecasts | Head of Retail Credit Risk Strategy |
| 1.3 | 2026-02-23 | Added automated weekly alert | Head of Retail Credit Risk Strategy |
