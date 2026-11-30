---
title: "Covered Bond Monthly Asset Coverage Test"
id: sop-covered-bond-monthly-test
division: treasury
classification: internal
doc_type: sop
owner: "Head of Securitization"
version: "1.6"
effective: 2026-02-23
review: 2027-02-23
summary: "How Securitization cuts the cover pool, indexes property values, runs the monthly asset coverage test, issues the investor report and substitutes ineligible loans."
systems: [treasury-ops, mooring-servicing]
policies: [liquidity-risk-policy]
refers_to: [covered-bond-asset-coverage, covered-bond-asset-coverage-parameters]
related: [treasury-securitization-overview, funding-programmes, sop-nha-mbs-pooling, sop-wholesale-funding-issuance]
---

# Covered Bond Monthly Asset Coverage Test

## Purpose

Covered bonds are backed by a pool of residential mortgages that sits beside the bank's own balance sheet. Investors and the regulator need confidence that the pool is always large and good enough to repay the bonds. This procedure sets the monthly cycle: take a snapshot of the pool, update property values, run the asset coverage test, report to investors and replace loans that no longer qualify.

## Scope

The covered bond programme's cover pool and the loans transferred to the guarantor entity, using servicing data from Mooring Servicing and the calculation tool in Sounding Line. Bond issuance is covered by *Wholesale Debt Issuance*.

## Roles

| Role | Responsibility |
|---|---|
| Securitization analyst | Cuts the pool, runs the test, prepares the report |
| Mortgage servicing data owner | Confirms the servicing extract |
| Cover pool monitor | Independent party that checks the test on the schedule set by the programme |
| Securitization reviewer | Reviews the test and the report |
| Head of Securitization | Approves the investor report |
| Treasury Legal | Advises on eligibility criteria and covenants |

## Trigger and frequency

Monthly, on the calculation date set in the programme documents, with the investor report following in the days after.

## Before you start

You need the pool extract from Mooring Servicing as at the calculation date, the latest property price indices, the outstanding covered bond balances in Sounding Line and the eligibility criteria from the programme documents.

## Procedure

1. **Cut the pool.** The analyst extracts all loans in the cover pool at the calculation date from Mooring Servicing with balances, arrears status, property details and insurance. The data owner signs off the extract.
2. **Check eligibility.** Test each loan against the criteria: first-ranking residential mortgage, loan size, loan-to-value, arrears, valid insurance, and location. Loans failing the criteria are flagged.
3. **Index property values.** Update each property's value using the regional house price index, as described in *Covered Bond Asset Coverage Test*. Loan-to-value ratios are then recalculated.
4. **Run the test.** Compute the asset coverage test by applying the haircuts and caps in the parameter schedule to the adjusted pool and comparing it with the bonds outstanding.
5. **Review.** The reviewer checks the data, the recalculation of a sample of loans and the result, and explains movements since last month.
6. **Cure a shortfall or remove loans.** If the test result is close to or below its required level, or loans are ineligible, the Head of Securitization decides which loans to remove and which to add from the eligible mortgage pool, and Mooring Servicing records the transfers.
7. **Issue the investor report.** After approval, publish the report to investors, the trustee and the rating agencies, including pool statistics and test results.
8. **Coordinate the monitor.** Send the data and workings to the cover pool monitor at the intervals the programme requires.

## Controls

Sign-off of the extract by the data owner; four-eyes on the test; independent recalculation by the cover pool monitor; reconciliation of the pool balance to Mooring Servicing and to the ledger; change control on the index methodology.

## Exceptions and escalation

A failed test, an uncured shortfall or a failure to deliver the report on time goes to the Head of Securitization, the Group Treasurer and Treasury Legal the same day, as the programme documents may require notices to the trustee.

## Records

Extracts, workings, reports and transfer records are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Test completed by the calculation deadline, reports issued on time, ineligible loans replaced inside the programme period, monitor findings closed.

## Related documents

*Covered Bond Asset Coverage Test*, *Funding Programmes*, *NHA MBS Pooling and Canada Mortgage Bond Sales*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.5 | 2025-07-14 | Monitor coordination step added | Head of Securitization |
| 1.6 | 2026-02-23 | Eligibility test list revised | Head of Securitization |
