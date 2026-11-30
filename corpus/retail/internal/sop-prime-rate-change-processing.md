---
title: "Prime Rate Change Processing"
id: sop-prime-rate-change-processing
division: retail
classification: internal
doc_type: sop
owner: "Head of Mortgages and Home Equity"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay approves a prime rate change after a Bank of Canada decision, updates rate tables across servicing systems, recalculates adjustable-rate payments and notifies clients."
systems: [mooring-servicing, keelson, cardinal, tidewater]
products: [variable-mortgage, home-equity-line, personal-loc]
policies: [change-mgmt-standard, fair-treatment]
refers_to: [variable-rate-mortgage-trigger-rate, variable-rate-mortgage-trigger-rate-parameters, heloc-interest-and-limit, heloc-interest-and-limit-parameters]
related: [sop-trigger-rate-client-outreach, sop-heloc-limit-review, variable-mortgage-pricing-and-parameters, variable-mortgage-operating-guide]
---

# Prime Rate Change Processing

## Purpose

When the Bank of Canada changes its policy rate, Juniper Bay normally changes its prime lending rate on the same day. This procedure makes sure the new prime is approved, loaded in every system that prices off it, and reflected in payments and client notices without error.

## Scope

It covers every product priced as prime plus or minus a spread: variable-rate mortgages (adjustable and fixed payment), home equity lines, personal lines of credit and variable-rate personal loans. It does not cover fixed-rate products or deposit rates, which follow *Deposit Rate Change Implementation*.

## Roles

| Role | Responsibility |
|---|---|
| Head of Mortgages and Home Equity | Coordinates the change and signs the go-live |
| Treasury Pricing Desk | Proposes the new prime |
| Chair of ALCO or delegate | Approves the prime rate change |
| Rate Table Administrator | Loads the rate in each system |
| Servicing Operations Lead | Verifies recalculation in Mooring Servicing and Keelson |
| Card and Deposit Platform Owners | Confirm Cardinal and Tidewater tables |
| Client Communications Lead | Sends notices through Signal Flag |

## Trigger and frequency

Each scheduled Bank of Canada announcement date, and any unscheduled move. The procedure runs on the announcement day; the rate takes effect the next business day, or the day stated in the announcement.

## Before you start

Have the announcement, the overnight rate sheet and the change calendar entry open. Check that a freeze window is not in force under the *Technology Change Management Standard*.

## Procedure

1. **Prepare in advance.** Two business days before every scheduled announcement the Rate Table Administrator stages a draft rate table for a move up, a move down and no change, and the Servicing Operations Lead confirms the regression pack is ready.
2. **Propose prime.** After the announcement the Treasury Pricing Desk sends the proposed prime to the ALCO delegate within 30 minutes.
3. **Approve.** The delegate approves by recorded email or the approvals tool. Without a recorded approval no table may be loaded.
4. **Load the tables.** The Rate Table Administrator loads the approved prime in Mooring Servicing, Keelson, Cardinal (for cards tied to prime) and Tidewater (for products referenced there), setting the effective date. A second administrator checks each load before activation.
5. **Run the overnight reprice.** Mooring Servicing recalculates interest on variable-rate mortgages from the effective date. For adjustable-rate mortgages it recalculates the payment on the remaining amortization. For fixed-payment mortgages it keeps the payment and updates the interest and principal split.
6. **Flag trigger-rate crossings.** Mooring Servicing produces a list of fixed-payment mortgages where the new rate is at or above the trigger rate. Pass it to the team running *Trigger Rate Monitoring and Client Outreach*.
7. **Recalculate lines of credit.** Keelson updates the rate and the minimum payment on personal lines of credit. The home equity line interest follows the method in *Home Equity Line Interest and Readvanceable Limit*.
8. **Verify.** The Servicing Operations Lead compares a sample from each system to an independent calculation, covering several payment frequencies, and signs the verification record by 09:00 ET on the effective date.
9. **Notify clients.** Client Communications sends notices through Signal Flag and by mail where required, stating the new rate and the new payment. Notices go out no later than the effective date for payment changes.
10. **Update public rates.** The website and branch rate sheets are updated by Digital Channels and the Branch Network using the approved prime.

## Controls

- Approval before load; maker-checker on every table.
- A reconciliation of account counts repriced to account counts in each system.
- Rollback instructions are held by the Rate Table Administrator for each system.

## Exceptions and escalation

If a load fails or a sample shows a variance, the Servicing Operations Lead stops activation and escalates to the Head of Mortgages and Home Equity. A wrong rate that reached clients is an incident under the *Technology and Cyber Incident Management Standard*; the Head decides on corrections and refunds. Interest owed to clients is corrected from the effective date.

## Records

The announcement, approval, load logs, verification record and notice proofs are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Tables loaded and verified before the first interest accrual at the new rate; notices sent by the effective date. Measures: late or wrong loads, sample variances and rework hours.

## Related documents

*Variable-Rate Mortgage Repricing and Trigger Rate* and *Parameter Schedule*; *Home Equity Line Interest and Readvanceable Limit* and *Parameter Schedule*; *Trigger Rate Monitoring and Client Outreach*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-03-10 | Added Cardinal table check | Head of Mortgages and Home Equity |
| 2.2 | 2026-06-01 | Verification deadline set at 09:00 ET | Head of Mortgages and Home Equity |
