---
title: "Finance Data Modernization: Steering Committee Status Report"
id: finance-data-modernization-status-report
division: finance
classification: confidential:finance
doc_type: programme-status
owner: "Chief Financial Officer"
version: "1.0"
effective: 2026-09-25
summary: "Status of Finance Data Modernization as of September 2026: budget against spend, RAG status, milestones, risks, issues and decisions needed."
systems: [anchor, ledgerline, tributary, ifrs9-engine, meridian-risk, keystone-alm]
policies: [data-governance-policy]
refers_to: [finance-data-modernization-charter]
related: [finance-strategy-fy2027, finance-business-plan-fy2027, faster-close-status-report, finance-quarterly-review-fy2026-q3, finance-operating-model]
---

# Finance Data Modernization: Steering Committee Status Report

## Overall status

**Amber.** The programme delivered its first governed finance datasets in Tributary in August and is running two management reports in parallel with the existing spreadsheet packs. It is amber because of a forecast overspend in FY2026, a dependency on lineage tooling owned by Data and Analytics, and the late delivery of one vendor interface for Meridian risk data. The report is for the steering committee chaired by the Chief Financial Officer, with the Chief Data and Analytics Officer and the Chief Operating and Technology Officer as members. The scope and governance are in the *Finance Data Modernization: Programme Charter*.

## Budget and spend

| Measure | CAD million |
|---|---|
| Total approved programme budget (FY2025 to FY2028) | 118.4 |
| Spent to date (through September 2026) | 61.7 |
| FY2026 approved budget | 33.2 |
| FY2026 forecast | 34.9 |
| Remaining to spend | 56.7 |
| FY2027 request | 27.6 |

The FY2026 forecast is CAD 1.7 million above budget because the data engineering vendor needed extra capacity for the Meridian interface and because the lineage dependency pushed work into the fourth quarter. The overspend is absorbed within the total programme budget by moving CAD 1.7 million from the FY2028 contingency, subject to steering committee approval below.

## Milestones

| Milestone | Date | Status |
|---|---|---|
| Finance data layer design approved | January 2026 | Complete |
| First governed datasets in Tributary | August 2026 | Complete |
| Parallel run of two management reports | September 2026 to January 2027 | In progress |
| Retire first group of spreadsheet reporting packs | Q2 FY2027 | On track |
| Provision and Ledgerline datasets in the layer | Q4 FY2027 | At risk |
| Full production and legacy mart retirement | Q3 FY2028 | Planned |

## Risks

1. **Lineage tooling.** The data catalogue's lineage features arrive a quarter late, delaying evidence for the controls over the datasets. Mitigation: manual lineage documentation for the first two datasets.
2. **Capacity.** Anchor and Ledgerline specialists are shared with *Faster Close*. A conflict at a close week stops programme work.
3. **Source data quality.** Duplicated customer hierarchy attributes in two upstream systems produce reconciling differences in the first datasets.
4. **Adoption.** Business users in Financial Planning and Analysis may keep their own spreadsheet extracts; communication and a retirement date are needed.

## Issues

- The Meridian risk data interface was delivered three weeks late and failed its first test cycle. A fix is scheduled before the October release.
- A control gap was found: two datasets lacked an owner on the data governance register. Owners were named on September 15.

## Decisions needed

1. Approve the CAD 1.7 million reallocation from the FY2028 contingency to FY2026.
2. Confirm the retirement date for the first spreadsheet packs at the end of Q2 FY2027.
3. Endorse the FY2027 request of CAD 27.6 million for the *Finance Business Plan and Budget FY2027*.
