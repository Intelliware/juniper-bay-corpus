---
title: "Climate Scenario Run and Results Review Procedure"
id: risk-climate-and-environmental-risk-procedure
division: risk
classification: internal
doc_type: procedure
owner: "Head of Climate and Environmental Risk"
version: "1.3"
effective: 2026-06-08
review: 2027-06-08
summary: "How Climate and Environmental Risk designs, runs, validates and reports a climate scenario analysis."
systems: [esg-data, riskrate, model-inventory]
policies: [climate-risk-policy, stress-testing-policy, model-risk-policy]
refers_to: [climate-risk-policy-limits-schedule]
related: [risk-climate-and-environmental-risk-overview, climate-scenario-analysis-charter, osfi-b15-compliance-mapping, stress-testing-policy]
---

# Climate Scenario Run and Results Review Procedure

## Purpose and scope

This procedure describes how Climate and Environmental Risk runs a climate scenario analysis on the credit portfolio and reports the results. It applies to the annual cycle and to ad hoc runs requested by the Enterprise Risk Committee. Thresholds that bear on appetite or action are in the *Climate Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Scenario lead | Designs scenarios and runs the analysis |
| Data steward | Prepares and quality assures exposure and emissions data |
| Credit risk liaison (Wholesale and Retail) | Provides portfolio knowledge, reviews outputs |
| Model Risk Management | Validates the models at the scope agreed in the validation plan |
| Head of Climate and Environmental Risk | Approves the results for reporting |

## Steps

1. **Plan.** The scenario lead proposes the scope: portfolios, horizon, transition and physical scenarios and the reference pathways. The plan is agreed with Enterprise Risk and Risk Appetite so it is aligned with the enterprise stress testing calendar.
2. **Prepare data.** The data steward extracts exposures from the credit data mart and matches borrowers to sectors, locations and financed emissions data in Greenwater. Gaps are filled by proxy methods in the approved methodology, with the coverage recorded.
3. **Check data.** The data steward reconciles exposures to the general ledger and documents proxies and exclusions.
4. **Run.** The scenario lead applies the scenario paths to rating migrations, probabilities of default and loss given default for each sector and region. Results are produced by sector, geography and risk driver.
5. **Review.** Credit risk liaisons review the outputs for reasonableness and challenge sector-level results. Unexplained movements are re-run or explained.
6. **Validate.** Model Risk Management reviews methodology changes and checks calculations on a sample.
7. **Approve.** The Head of Climate and Environmental Risk approves the results and the statement of limitations.
8. **Report.** Results go to the Enterprise Risk Committee, then the Risk Committee of the Board, with implications for adjudication, pricing guidance and disclosure. Finance and Sustainability receive the data they need for the Sustainability and Climate Disclosure Policy.
9. **Follow up.** Actions, such as adjudication overlays or data improvements, are logged in Bulwark and tracked.

## Controls

- Every run is reproducible: inputs, code version and assumptions are stored with the output.
- Independent reasonableness review by a second analyst.
- Data coverage and proxy use are disclosed in every report.

## Records

Run documentation, approvals and reports are retained under the Records Management and Retention Policy.
