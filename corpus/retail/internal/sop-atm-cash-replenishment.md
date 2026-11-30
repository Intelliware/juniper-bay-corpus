---
title: "ATM Cash Forecasting and Replenishment"
id: sop-atm-cash-replenishment
division: retail
classification: internal
doc_type: sop
owner: "Head of Branch Network"
version: "2.3"
effective: 2026-06-01
review: 2027-06-01
summary: "How the ATM cash team forecasts demand, orders cash from the cash centre, schedules armoured carrier fills, reconciles cassettes and handles out-of-cash incidents."
systems: [atm-fleet, vaultline]
policies: [operational-risk-framework, third-party-risk-policy, physical-security]
refers_to: [branch-cash-limits-and-balancing, branch-cash-limits-and-balancing-parameters]
related: [atm-fleet-runbook, atm-fleet-system-overview, vaultline-runbook, sop-teller-balancing]
---

# ATM Cash Forecasting and Replenishment

## Purpose

This procedure keeps the Juniper Bay ATM fleet stocked with the right cash at the right time without leaving idle cash in machines. It covers forecasting, ordering, carrier schedules, cassette reconciliation and the response when an ATM runs out of cash.

## Scope

Proprietary ATMs monitored in Shoreline ATM, both at branches and at off-site locations, for the cash side only. Hardware faults and software issues belong to the *Shoreline ATM Operations Runbook*. Cash in teller drawers and branch vaults follows *Teller and Vault Daily Balancing*.

## Roles

| Role | Responsibility |
|---|---|
| ATM Cash Forecaster | Prepares and adjusts the forecast, places orders |
| ATM Operations Coordinator | Schedules carrier fills and monitors cash alerts |
| Cash Centre Analyst | Prepares cassettes and orders in Vaultline |
| Armoured carrier (third party) | Delivers and loads cash under contract |
| Branch Manager | Witnesses loads at branch ATMs and confirms counts |
| Finance (Financial Reporting) | Reconciles ATM cash to the ledger in Anchor |

## Trigger and frequency

The forecast is regenerated nightly. Orders go to the cash centre by 13:00 ET two business days before a fill. Cassette reconciliation is done on every load and on every unload.

## Before you start

You need access to the Shoreline ATM cash dashboard and Vaultline cash orders. Carrier schedules and contract service windows are held in the third-party register.

## Procedure

1. **Review the overnight forecast.** The ATM Cash Forecaster opens the Shoreline ATM forecast, which projects withdrawals by ATM and denomination from transaction history, calendar events such as paydays and long weekends, and local factors such as festivals or branch closures.
2. **Adjust for known events.** The forecaster applies manual adjustments for events not in the history, such as a new ATM, a nearby branch closure or a planned system downtime, and records the reason in the forecast log.
3. **Set the fill plan.** For each ATM, compare the forecasted demand to cassette capacity and the minimum cash level in the *Branch Cash Limits and Teller Balancing: Parameter Schedule*. Mark an ATM for fill when its projected cash will fall below the minimum before the next scheduled visit.
4. **Place the cash order.** The forecaster totals the fills by cash-centre and denomination and submits the order in Vaultline by 13:00 ET two business days ahead. The ATM Operations Coordinator reviews the order against the previous week and approves it.
5. **Schedule the carrier.** The coordinator sends the route list to the armoured carrier through the carrier portal. A change within 24 hours needs the Head of Branch Network's delegate to approve a rush fee.
6. **Prepare cassettes.** The cash centre fills sealed cassettes per the order, counts and records their serial numbers and totals in Vaultline, and hands them to the carrier under signature.
7. **Load the ATM.** The carrier crew loads the ATM under dual control. At a branch ATM, the Branch Manager or a designate witnesses and signs. The crew enters the loaded totals into Shoreline ATM using the field terminal.
8. **Reconcile cassettes.** After load, Shoreline ATM compares loaded cash with the opening balance and the dispense counters. At the next unload, the cash centre counts what is returned and compares it to the machine's counters.
9. **Clear differences.** The coordinator investigates any difference, first against the carrier delivery receipt, then against ATM journals. Unresolved items are logged as a cash variance for Finance.
10. **Post the ledger entry.** Finance posts ATM cash movements to Anchor from the Vaultline file and confirms the reconciliation each month end.

## Out-of-cash incidents

1. The coordinator receives the Shoreline ATM alert when an ATM reaches its low-cash or empty status and opens an incident.
2. The ATM is set to out of service with a message that directs clients to the nearest ATM.
3. The coordinator arranges an emergency fill with the carrier and tells the Branch Manager.
4. A repeat out-of-cash at the same ATM within a month leads to a forecast review by the forecaster and a new minimum level.
5. Out-of-cash at five or more ATMs at once is treated as a major incident under *Major Incident Management*.

## Controls

- Dual control at cassette loading and unloading.
- Cassette serial numbers and seal numbers are recorded at every step.
- Monthly reconciliation of ATM cash in Vaultline to Anchor, reviewed by Finance and signed off by the Head of Branch Network.
- Quarterly review of carrier performance in the third-party register.

## Exceptions and escalation

A seal found broken or a cassette with a different weight is not loaded; the coordinator informs Branch Security and Cash Control straight away. Suspected ATM tampering goes to Corporate Security. A carrier missing a route is escalated to the third-party manager and reported in the next carrier review.

## Records

Forecast logs, order files, load receipts and reconciliations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Out-of-cash minutes as a share of ATM minutes in service, reported weekly.
- Percentage of fills completed in the scheduled window.
- Forecast accuracy by denomination.
- Unreconciled cassette differences older than ten business days (target: none).

## Related documents

*Branch Cash Limits and Teller Balancing: Parameter Schedule*; *Shoreline ATM Operations Runbook*; *Teller and Vault Daily Balancing*; *Major Incident Management*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-01-20 | First issue | Head of Branch Network |
| 2.0 | 2025-08-04 | Carrier portal replaced fax confirmation | Head of Branch Network |
| 2.3 | 2026-06-01 | Added repeat out-of-cash review | Head of Branch Network |
