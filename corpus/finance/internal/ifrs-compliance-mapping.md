---
title: "Meeting International Financial Reporting Standards (IFRS 9, IFRS 17): Compliance Mapping"
id: ifrs-compliance-mapping
division: finance
classification: internal
doc_type: regulatory-mapping
owner: "Chief Financial Officer"
version: "2.1"
effective: 2026-03-02
review: 2027-03-02
summary: "How Juniper Bay's accounting policies, processes and systems map to the main requirements of IFRS 9 on financial instruments and IFRS 17 on insurance contracts."
systems: [ifrs9-engine, anchor, ledgerline, actuarial-engine, riskrate, tributary]
policies: [accounting-policy-manual, model-risk-policy, disclosure-policy]
related: [accounting-policy-manual, finance-accounting-policy-procedure, finance-accounting-policy-overview, model-risk-policy, disclosure-committee-terms-of-reference]
---

# Meeting International Financial Reporting Standards (IFRS 9, IFRS 17): Compliance Mapping

## Purpose

This mapping shows how Juniper Bay applies the main requirements of IFRS 9 (financial instruments) and IFRS 17 (insurance contracts). It is a working tool for Finance, Risk Management and Juniper Bay Insurance, summarizing requirements in plain terms. It is not legal, accounting or regulatory guidance and does not reproduce the standards.

## IFRS 9 mapping

| Requirement in plain terms | How Juniper Bay addresses it | Owner | Evidence |
|---|---|---|---|
| Classify financial assets by business model and cash flow characteristics | Classification decisions made when a product is approved and recorded in the product accounting memo; reviewed annually | Head of Accounting Policy | Product accounting memos, *Accounting Policy Manual* |
| Recognize expected credit losses, not just incurred losses | Provision calculates the allowance each month for the full in-scope portfolio, with the quarterly review in *Expected Credit Loss Allowance Review: Operating Procedure* | Head of Accounting Policy, Data and Analytics | Review packs, Provision run logs |
| Three-stage model and significant increase in credit risk | Staging rules are defined in the methodology; changes are approved at the Enterprise Risk Committee | Head of Accounting Policy, Chief Risk Officer | Staging methodology, ERC minutes |
| Forward-looking, probability-weighted information | Macroeconomic scenarios and weights proposed by Risk Management and approved before each quarter-end | Chief Risk Officer | Scenario approvals |
| Use of judgment and overlays where models are limited | Post-model adjustments documented, jointly approved and reported to the Disclosure Committee | Head of Accounting Policy | Overlay papers |
| Model governance | Models validated by Model Risk Management; changes follow the change standard | Head of Model Risk Management | Validation reports |
| Hedge accounting and fair value | Documentation at inception and periodic effectiveness testing; fair value hierarchy applied | Head of Accounting Policy, Head of Financial Reporting | Hedge files, valuation controls |
| Disclosures about credit risk and the allowance | Notes to the statements prepared by Financial Reporting and reviewed by the Disclosure Committee | Head of Financial Reporting | Statements, Committee minutes |

## IFRS 17 mapping

| Requirement in plain terms | How Juniper Bay addresses it | Owner | Evidence |
|---|---|---|---|
| Measure insurance contracts at current estimates of cash flows, risk adjustment and the contractual service margin | Measurement models in Soundings, run by Juniper Bay Insurance's actuarial team and validated by the Appointed Actuary | Head of Insurance Accounting | Model outputs and validation memos |
| Group contracts by portfolio and cohort | Grouping rules held in Soundings; reviewed each year | Head of Insurance Accounting | Grouping documentation |
| Recognize insurance revenue as service is provided | Revenue calculated by Soundings and posted to Anchor | Head of Financial Reporting | Journal and reconciliation records |
| Disclose insurance contract balances and judgments | Prepared with the Appointed Actuary for the entity and group statements | Head of Financial Reporting | Statements |
| Consolidation into group results | Insurance entity results consolidated in Ledgerline with eliminations | Head of General Ledger and Consolidation | Consolidation workings |

## Controls that cut across the standards

- **Journal and reconciliation controls** in the month-end close.
- **Sub-certification** from model owners and business units each quarter.
- **External audit** of the annual statements and review of interim statements.
- **Internal Audit** periodic reviews of model governance and allowance processes.

## Known gaps and actions

| Gap | Action | Owner | Target date |
|---|---|---|---|
| Provision scenario runs use a large share of the close window | Performance refresh planned in the FY2027 business plan | Head of Accounting Policy | Q3 FY2027 |
| Lineage from source systems to Provision inputs is partly documented by hand | Automated lineage through Tributary under *Finance Data Modernization* | Chief Data and Analytics Officer | Q4 FY2027 |
| Standard on presentation and disclosure in financial statements (new) not yet implemented | Impact assessment and dry run on interim data | Head of Accounting Policy | Dry run by Q3 FY2027 |

## Review

The Head of Accounting Policy reviews this mapping annually and when a standard changes, with Regulatory Compliance Management.
