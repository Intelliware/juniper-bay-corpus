---
title: "Monthly Credit Concentration Reporting"
id: sop-credit-concentration-reporting
division: risk
classification: internal
doc_type: sop
owner: "Head of Wholesale Credit Risk"
version: "2.4"
effective: 2026-07-20
review: 2027-07-20
summary: "How Wholesale Credit Risk produces the monthly single-name, sector and country concentration reports, tests them against limits and prepares large exposure reporting."
systems: [riskrate, meridian-risk]
policies: [credit-risk-policy, wholesale-credit-policy]
committees: [credit-committee, erc]
refers_to: [credit-concentration-limits, credit-concentration-limits-parameters]
related: [sop-counterparty-limit-monitoring, credit-risk-policy-limits-schedule, osfi-b15-compliance-mapping, risk-wholesale-credit-risk-procedure]
---

# Monthly Credit Concentration Reporting

## Purpose

To show senior management and the Board where credit risk is concentrated by borrower group, sector and country, and to confirm that the bank remains within its concentration limits and within the regulator's large exposure rules.

## Scope

All credit exposure in the banking book of the bank and its subsidiaries: drawn loans, undrawn commitments, guarantees and derivative credit exposure. Trading book issuer risk is reported by Market Risk.

## Roles

| Role | Responsibility |
|---|---|
| Portfolio analyst | Builds the monthly exposure data set and reports |
| Credit data steward | Reconciles exposure to the ledger and maintains connected-group hierarchies |
| Sector specialist | Reviews sector and country classifications |
| Head of Wholesale Credit Risk | Reviews and signs the pack |
| Senior Credit Committee | Reviews limit excesses and approves actions |
| Regulatory Reporting (Finance) | Files the large exposure return |

## Trigger and frequency

Monthly, with the pack issued by working day 8 after month end. Single-name excesses found between cycles are reported on discovery.

## Procedure

1. The credit data steward loads month-end exposure from RiskRate and the lending systems into Meridian and reconciles total exposure to the Anchor balance sheet. Differences are explained.
2. The steward updates connected-group hierarchies from the borrower master, applying the control and economic dependence tests in the *Credit Concentration Measurement* methodology.
3. The portfolio analyst aggregates exposure by connected group, using the measure of exposure defined in the methodology, and compares each group with its limit.
4. The analyst aggregates exposure by sector and by country of risk, and applies the sector and country mappings approved by the sector specialist.
5. The analyst ranks the largest groups and sectors, compares them with the prior month, and identifies the five largest movements and their causes.
6. The analyst flags every limit at or above the warning level and every excess, using the limits in the *Credit Risk Policy: Limits and Delegated Authorities Schedule* and the parameters in the schedule named below.
7. For each excess, the relationship credit officer proposes the action: sell-down, syndication, hedging, collateral or an approved temporary excess.
8. The sector specialist reviews classification changes, new sectors and any borrower reassigned between sectors.
9. The analyst prepares the report pack with tables, charts and commentary on trends and tail risks.
10. The Head of Wholesale Credit Risk reviews the pack and signs it. Excesses go to the Senior Credit Committee, and the pack goes to the Enterprise Risk Committee.
11. For exposures above the regulatory large exposure threshold, the analyst prepares the data for Regulatory Reporting, who file the return with OSFI within the deadline in the return calendar.
12. The analyst stores the pack and the data set and archives the month in Meridian.

## Controls

- Reconciliation of exposure to the ledger signed by the steward and reviewed by the analyst.
- Hierarchy changes require approval from the credit data steward's supervisor.
- Limit tests are automated in Meridian; manual overrides are logged.
- Large exposure return data reconciled to the monthly pack.

## Exceptions and escalation

If reconciliation breaks cannot be cleared by the sixth working day, the analyst reports them in the pack with an estimated effect. A new unauthorized excess is reported to the Head of Wholesale Credit Risk the same day and the Chief Risk Officer within one working day.

## Records

Packs, data sets, hierarchy changes and approvals are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Pack issued by working day 8; reconciliation breaks open at issue; excesses older than the approved period.

## Related documents

*Credit Concentration Measurement*; *Credit Concentration Measurement: Parameter Schedule*; *Counterparty Limit Monitoring*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.3 | 2026-01-19 | Hierarchy approval control added | Head of Wholesale Credit Risk |
| 2.4 | 2026-07-20 | Large exposure data step | Chief Risk Officer |
