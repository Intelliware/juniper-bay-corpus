---
title: "Faster Close: Programme Charter"
id: faster-close-charter
division: finance
classification: internal
doc_type: programme-charter
owner: "Chief Financial Officer"
version: "2.1"
effective: 2026-01-19
review: 2027-01-19
summary: "The charter for Faster Close: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [anchor, ledgerline, ifrs9-engine, tidewater, keelson, cardinal, current, ballast, tributary]
policies: [accounting-policy-manual]
refers_to: [faster-close-status-report]
related: [finance-financial-reporting-procedure, finance-data-modernization-charter, finance-financial-reporting-overview, finance-operating-model, finance-strategy-fy2027]
---

# Faster Close: Programme Charter

## Problem

Juniper Bay's month-end close takes longer than the group wants. Results reach management and the Board later than they should, the close consumes a great deal of effort in the first week of every month and the quarter-end and year-end timetables leave little margin for the audit, the Disclosure Committee and the regulators. The causes are well known: late or inconsistent sub-ledger cut-off, accounts that are reconciled by hand, manual journals, intercompany differences found at the last minute and an expected credit loss run that takes a large part of the calendar.

## Objectives

1. Shorten the monthly close in steps, without any loss of control quality.
2. Cut the number of manual journals and manual reconciliations.
3. Make the close calendar visible, owned and tracked in Ledgerline.
4. Release capacity from routine work to analysis and business partnering.
5. Make a shorter quarter-end timetable possible while still leaving enough time for the Disclosure Committee and the external auditor.

Targets and spend are confidential and are reported in the *Faster Close: Steering Committee Status Report*.

## Scope

**In scope:** the close calendar and cut-off times; sub-ledger interfaces from Tidewater, Keelson, Cardinal, Current and Ballast into Anchor; reconciliation matching and certification; journal approval workflow; intercompany matching; consolidation adjustments in Ledgerline; performance of the Provision run within the close window.

**Out of scope:** replacement of the general ledger; the redesign of the chart of accounts, except where needed for automation; the annual audit timetable.

## Workstreams and milestones

| Workstream | Milestone | Target |
|---|---|---|
| Close calendar | Calendar with named owners in Ledgerline | March 2026 |
| Reconciliation | Matching rules for deposit and card accounts | June 2026 |
| Journals | Approval workflow in Anchor | July 2026 |
| Cut-off | Card sub-ledger cut-off change | Q1 FY2027 |
| Intercompany | Automated matching and elimination | Q3 FY2027 |
| Consolidation | Automated consolidation adjustments | Q1 FY2028 |

## Governance

The steering committee is chaired by the Chief Financial Officer and includes the Head of Financial Reporting (programme sponsor), the Head of Accounting Policy, the Head of Regulatory Reporting, the Chief Operating and Technology Officer and the Head of Application Engineering. It meets monthly. The Head of General Ledger and Consolidation leads delivery and the programme manager in the Office of the CFO provides planning and reporting. Quarterly progress is reported to the Audit Committee.

## Dependencies

- **Finance Data Modernization**, which delivers the governed datasets that several automation steps rely on.
- **Vendor releases** for Anchor and Ledgerline.
- **Product system owners** for the cut-off times of their feeds.
- **Data and Analytics**, which runs Provision.
- Wealth Operations and the insurance entity for their sub-ledger submissions.

## Risks

| Risk | Mitigation |
|---|---|
| Vendor releases are late | Early plans with the vendor; workaround designs |
| Programme work competes with the close for the same people | Change freeze in close weeks; dedicated team |
| Control weakened in the push for speed | Control owners review each change; Internal Audit informed |
| Process change fatigue among account owners | Simplified exception queues; training before each release |
