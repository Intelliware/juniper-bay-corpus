---
title: "Finance Data Modernization: Programme Charter"
id: finance-data-modernization-charter
division: finance
classification: internal
doc_type: programme-charter
owner: "Chief Financial Officer"
version: "2.0"
effective: 2026-01-26
review: 2027-01-26
summary: "The charter for Finance Data Modernization: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [anchor, ledgerline, tributary, ifrs9-engine, meridian-risk, keystone-alm, capital-calc]
policies: [data-governance-policy]
refers_to: [finance-data-modernization-status-report]
related: [faster-close-charter, finance-operating-model, finance-financial-reporting-overview, finance-regulatory-reporting-overview, data-governance-policy]
---

# Finance Data Modernization: Programme Charter

## Problem

Finance builds its financial, regulatory and management reports from a mixture of ledger extracts, product system feeds, spreadsheets and a number of departmental data marts. The same number can be calculated in more than one place, with different cut-off times and rules. Reconciliation between the ledger, regulatory returns and management reports takes people time in every close. Data lineage, the ability to show where a reported number came from, is partly documented by hand, which makes audit and regulatory questions slow to answer and makes it harder to meet the principles of the *Data Governance Policy*.

## Objectives

1. Create one governed finance data layer in Tributary that holds the ledger, the allowance, regulatory and management data on common definitions.
2. Replace spreadsheet reporting packs with reports produced from the governed data.
3. Make lineage from source to reported figure automatic and auditable.
4. Reduce the effort and the risk of reconciling finance, risk and regulatory numbers.
5. Support the *Faster Close* programme and the regulatory reporting calendar by making data available earlier and in a consistent form.

Budget, targets and spend are reported to the steering committee and are confidential; see the *Finance Data Modernization: Steering Committee Status Report*.

## Scope

**In scope:** ledger and sub-ledger data from Anchor; consolidation data from Ledgerline; allowance data from Provision; risk exposure data from Meridian; liquidity data from Keystone; capital data from Plimsoll; finance data stewardship; retirement of the finance data marts and spreadsheet reporting packs.

**Out of scope:** replacement of Anchor or Ledgerline; the Treasury and Risk data platforms except for the interfaces to Finance; the redesign of regulatory return templates.

## Milestones

| Milestone | Target |
|---|---|
| Design of the finance data layer approved | January 2026 |
| First governed datasets in Tributary | August 2026 |
| Parallel run of two management reports | September 2026 to January 2027 |
| First group of spreadsheet packs retired | Q2 FY2027 |
| Allowance and consolidation datasets in the layer | Q4 FY2027 |
| Full production and retirement of legacy marts | Q3 FY2028 |

## Governance

The steering committee is chaired by the Chief Financial Officer, with the Chief Data and Analytics Officer, the Chief Operating and Technology Officer, the Head of Financial Reporting, the Head of Regulatory Reporting and the Head of Financial Planning and Analysis. It meets monthly. The programme manager sits in the Office of the CFO. Design decisions go to the Architecture Review Board and data definitions to the Data and AI Governance Council. Technology change follows the *Technology Change Management Standard*.

## Dependencies

- **Tributary** capabilities for the catalogue, lineage and governed datasets, owned by Data and Analytics.
- **Slipway** integration for feeds from product systems.
- **Meridian**, **Keystone** and **Plimsoll** interfaces owned by Risk Management and Corporate Treasury.
- Specialist capacity shared with the *Faster Close* programme.

## Risks

| Risk | Mitigation |
|---|---|
| Lineage tooling arrives later than the milestones | Manual lineage for the first datasets; monitor with the Data and AI Governance Council |
| Upstream data quality causes reconciliation breaks | Data stewards named for each dataset; defect tracking with source owners |
| Users continue to keep their own spreadsheets | Retirement dates agreed with each reporting team |
| Competing demands on scarce specialists | Joint planning with *Faster Close* and protected capacity in close weeks |
