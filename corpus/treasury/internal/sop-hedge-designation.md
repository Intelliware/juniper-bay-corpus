---
title: "Hedge Designation and Effectiveness Testing"
id: sop-hedge-designation
division: treasury
classification: internal
doc_type: sop
owner: "Head of Asset-Liability Management"
version: "1.7"
effective: 2026-02-02
review: 2027-02-02
summary: "How hedge relationships are documented at inception, tested each month, de-designated when they fail and accounted for in the ledger."
systems: [keystone-alm, anchor]
policies: [irrbb-policy, accounting-policy-manual]
refers_to: [hedge-effectiveness-testing, hedge-effectiveness-testing-parameters]
related: [sop-irrbb-monthly-run, accounting-policy-manual, treasury-asset-liability-management-overview, irrbb-policy]
---

# Hedge Designation and Effectiveness Testing

## Purpose

Interest rate swaps used to hedge the banking book only qualify for hedge accounting if the relationship is documented when it starts and shown to work. Without hedge accounting, swap value changes hit profit and loss while the hedged item does not, which creates noise. This procedure sets the documentation, the monthly effectiveness test and the accounting entries that follow.

## Scope

Fair value and cash flow hedges of interest rate risk entered into by Asset-Liability Management, including hedges of fixed-rate mortgages, bonds, term deposits and forecast floating cash flows. Trading-book derivatives are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| ALM hedge analyst | Prepares documentation, runs tests |
| ALM hedge reviewer | Reviews documentation and results |
| Hedge accounting specialist in Finance | Confirms the qualification and the entries |
| Head of Asset-Liability Management | Approves designation and de-designation |
| Controller | Reviews monthly entries and disclosures |

## Trigger and frequency

At inception for each new relationship, monthly for testing, and on any change to the hedged item or the hedge.

## Before you start

You need the executed trade confirmation, the hedged item's identifiers in Keystone and the hedging strategy approved by ALCO. Hedge documentation must be complete on or before the day the relationship is designated.

## Procedure

1. **Prepare the documentation.** The analyst completes the hedge file: risk management objective, hedged item, hedging instrument, hedged risk, how effectiveness will be assessed, and the source of any ineffectiveness.
2. **Review.** The reviewer checks that the hedged item qualifies and that the hedge ratio is consistent with the risk management strategy. The accounting specialist confirms the file meets the accounting policy.
3. **Approve designation.** The Head of Asset-Liability Management signs the designation. Keystone records the relationship from the designation date, and Anchor receives the hedge accounting flag for the swap and hedged item.
4. **Test monthly.** At each month end, the analyst runs the effectiveness test set out in *Hedge Accounting Effectiveness Testing*, comparing changes in the value of the hedged item and the hedging instrument, and applying the criteria in its parameter schedule.
5. **Review results.** The reviewer checks the test inputs and the result. A result outside criteria is recorded as a failure and investigated.
6. **Handle failure.** If the relationship fails, the Head of Asset-Liability Management decides whether it can be rebalanced or must be de-designated. De-designation ends hedge accounting prospectively from the last passed test date or as the policy states.
7. **Post the entries.** Finance posts the monthly entries in Anchor: fair value adjustments of the hedged item, effective and ineffective portions, and the amortisation of any basis adjustment. The Controller reviews the entries.
8. **Disclose.** The accounting specialist provides the figures for the financial statement notes at each quarter end.

## Controls

Documentation completed before designation; four-eyes on every test; separation of dealing from testing and booking; quarterly review of all active hedge files by the accounting specialist; annual audit of a sample of relationships.

## Exceptions and escalation

A missing or late file means hedge accounting cannot be applied and the Controller is told the same day. Any failed test, any hedged item that is prepaid, sold or no longer probable, or any change in accounting policy, goes to the Head of Asset-Liability Management and the Controller.

## Records

Hedge files, test results, approvals and entries are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Files complete at designation, tests completed by the close calendar, failed relationships de-designated on time, accounting differences found by audit.

## Related documents

*Hedge Accounting Effectiveness Testing*, *Monthly IRRBB Measurement and Reporting*, *Accounting Policy Manual*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.6 | 2025-06-30 | Rebalancing option added | Head of Asset-Liability Management |
| 1.7 | 2026-02-02 | Disclosure step added | Head of Asset-Liability Management |
