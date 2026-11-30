---
title: "Block Order Allocation and Average Pricing"
id: sop-block-allocation
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Global Markets – Equities"
version: "1.8"
effective: 2026-04-27
review: 2027-04-27
summary: "How block orders for several accounts are pre-allocated, filled, averaged and allocated fairly, with review of allocation exceptions."
systems: [equities-oms, clearpoint]
policies: [conflicts-of-interest, trading-limits-policy]
related: [equity-trading-operating-guide, sop-best-execution-review, capital-markets-global-markets-equities-overview, sop-trade-capture-and-confirmation]
---

# Block Order Allocation and Average Pricing

## Purpose

When an institutional client or an internal portfolio places one large order that will be shared across several accounts, the shares must be divided fairly and at one price. This procedure sets out how the Equities desk instructs the allocation before trading, how partial fills are shared and how exceptions are reviewed, so that no account is favoured after the result is known.

## Scope

Block orders entered in Spinnaker for equities and exchange-traded products on behalf of two or more accounts, and settled through Clearpoint. Single-account orders and fixed-income block trades follow their desk guides.

## Roles

| Role | Responsibility |
|---|---|
| Sales trader | Takes the order and the allocation instruction from the client |
| Trader | Works the order in Spinnaker |
| Trading assistant | Enters and checks the pre-allocation, completes allocation after the fills |
| Equities Compliance officer | Approves exceptions and reviews monthly reports |
| Head of Global Markets – Equities | Owns the procedure |

## Trigger and frequency

Every block order for multiple accounts, on every trading day. The allocation must be complete before the end of the trade date.

## Before you start

Check that each account has a valid standing instruction in Clearpoint and that the client's allocation instruction is recorded in writing or on a recorded line.

## Procedure

1. **Record the pre-allocation.** Before the first execution, the trading assistant enters the account list and quantities in Spinnaker, time-stamped. The sales trader confirms the instruction with the client.
2. **Check the instruction.** The assistant confirms that account restrictions, cash and position availability, and client mandate limits are respected. Any account that cannot take its share is removed before trading starts, not after.
3. **Work the order.** The trader executes in one or more fills. Each fill is recorded in Spinnaker with venue, price, time and quantity.
4. **Average the price.** At the close of the order, Spinnaker computes the volume-weighted average price across all fills; every account receives the same average price.
5. **Allocate a full fill.** If the order is filled completely, each account receives its pre-allocated quantity.
6. **Allocate a partial fill.** If the order is partly filled, distribute the filled quantity pro rata to the pre-allocation, in round lots. Small remainders caused by rounding are allocated by the rotation rule in the desk's allocation policy, so that the same account does not always receive the odd lot.
7. **Send to settlement.** Spinnaker sends the allocations to Clearpoint for confirmation and affirmation.
8. **Review exceptions.** Any allocation that differs from the pre-allocation, other than by rounding, is an exception. Compliance reviews the reason and approves or rejects it before the end of the day.

## Controls

The pre-allocation is time-stamped and cannot be edited after the first fill without Compliance approval; the assistant cannot allocate to an account in which they have an interest; Compliance reviews a report of all exceptions and allocation patterns each month, looking for accounts that regularly receive better prices.

## Exceptions and escalation

An exception is a change to the pre-allocation, a late allocation or an allocation to a different account. The desk head decides with Compliance; repeated or unexplained exceptions are reported to the Head of Global Markets – Equities and the Chief Compliance Officer's delegate. Post-trade changes to favour any account are not permitted.

## Records

Pre-allocation instructions, fills, allocations and exception approvals are retained under the *Records Management and Retention Policy*, with recorded-line evidence.

## Service levels and measures

Allocations complete by the end of the trade date, exception rate, exceptions approved without delay, and allocation fairness measured by price dispersion across accounts.

## Related documents

*Institutional Equities: Staff Operating Guide*, *Best Execution Monitoring*, *Conflicts of Interest Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.7 | 2025-09-01 | Rotation rule added | Head of Global Markets – Equities |
| 1.8 | 2026-04-27 | Compliance monthly report | Head of Global Markets – Equities |
