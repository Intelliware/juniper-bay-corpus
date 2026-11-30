---
title: "Intraday Liquidity Monitoring"
id: intraday-liquidity-monitoring
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Treasury Operations"
version: "1.5"
effective: 2026-07-06
review: 2027-07-06
summary: "How Juniper Bay measures daily maximum intraday liquidity usage, available intraday liquidity and payment throughput on Lynx."
systems: [treasury-ops, lynx-gateway]
policies: [liquidity-risk-policy]
refers_to: [intraday-liquidity-monitoring-parameters, liquidity-risk-policy-limits-schedule]
related: [intraday-liquidity-monitoring-charter, treasury-treasury-operations-procedure, liquidity-risk-policy, lcr-calculation, osfi-lar-compliance-mapping]
---

# Intraday Liquidity Monitoring

## Purpose and scope

Large-value payments on Lynx, Canada's high-value payment system, settle in real time during the day, and Juniper Bay must have enough funds or collateral to cover payments it makes before it receives the payments it is owed. This methodology explains how Treasury Operations measures that need: the daily maximum intraday liquidity usage, the liquidity available at the start of the day, total payments, time-specific obligations and the pace at which payments are released. It covers payments settled through Lynx Gateway and recorded in Sounding Line, for Juniper Bay Bank and for Juniper Bay Payments Inc. as a participant through the bank. The limits, alert levels and throughput targets are in the *Intraday Liquidity Monitoring: Parameter Schedule*.

## Formula

Step 1. Net position at each moment t of the day, from payments sent and received since opening:

```text
Net(t) = sum of payments received up to t - sum of payments sent up to t
```

Step 2. Daily maximum intraday liquidity usage, the deepest point of the net position:

```text
Maximum usage = max over t of ( - Net(t) ), floored at zero
```

Step 3. Liquidity available at the start of the day:

```text
Available = opening settlement balance + intraday credit capacity from collateral pledged to the central bank
Usage ratio = Maximum usage / Available
```

Step 4. Throughput, the share of the day's payment value released by time h:

```text
Throughput(h) = payments sent by time h / total payments sent in the day
```

Step 5. Time-specific obligations are payments that must settle by a fixed time (for example securities and foreign exchange settlement). Their on-time rate is the value settled by deadline divided by the value due.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Payments sent, received | Lynx payments by settlement time | CAD | Lynx Gateway, Sounding Line |
| Opening settlement balance | Balance at the central bank at the start of the day | CAD | Sounding Line |
| Collateral capacity | Credit available against collateral pre-positioned | CAD | Sounding Line, Margin Call |
| h | Clock time in Eastern time | hour | Sounding Line |
| Time-specific obligation | Payment with a settlement deadline | CAD | Sounding Line |

## Conventions

- The day runs from the opening of Lynx to its close and is measured in Eastern time. Payments are recorded at their settlement time, not their instruction time.
- Usage is measured on Lynx and the other systems in which the bank holds a settlement position, and reported by system and in total.
- Collateral capacity counts only collateral pre-positioned and eligible at the opening of the day. Collateral moved during the day is shown separately.
- Both the maximum usage and the time it occurred are recorded. Usage is stated in Canadian dollars; payments in other currencies are converted at the opening rate.
- Limit monitoring is moving to a 10-minute refresh as the monitoring programme completes. Until then the position is checked at least hourly, and more often once usage passes the operational alert level.
- Throughput is measured on the value of payments, not the number.
- A holiday in the United States affects foreign exchange settlement flows; these are flagged in the daily report.

## Worked example

Illustrative values, not current parameters. Available liquidity is an opening balance of CAD 18.0 billion plus CAD 74.0 billion of collateral capacity, CAD 92.0 billion in total. Hourly payment values in CAD billions are:

| Hour (ET) | Sent | Received | Net position | Throughput by end of hour |
|---|---|---|---|---|
| 08:00 to 09:00 | 12.4 | 7.6 | −4.8 | 5.4% |
| 09:00 to 10:00 | 22.4 | 15.2 | −12.0 | 15.2% |
| 10:00 to 11:00 | 33.6 | 24.4 | −21.2 | 29.8% |
| 11:00 to 12:00 | 31.6 | 24.8 | −28.0 | 43.6% |
| 12:00 to 13:00 | 25.2 | 23.2 | −30.0 | 54.5% |
| 13:00 to 14:00 | 20.8 | 23.6 | −27.2 | 63.6% |
| 14:00 to 15:00 | 27.2 | 25.6 | −28.8 | 75.4% |
| 15:00 to 16:00 | 29.6 | 26.4 | −32.0 | 88.3% |
| 16:00 to 17:00 | 19.6 | 22.8 | −28.8 | 96.9% |
| 17:00 to 18:00 | 7.2 | 10.4 | −25.6 | 100.0% |

Total payments sent are CAD 229.6 billion and total received CAD 204.0 billion. The deepest net position is −32.0 at the end of the 15:00 to 16:00 hour, so maximum usage is CAD 32.0 billion and the usage ratio is 32.0 / 92.0 = 34.8%. The bank ends the day CAD 25.6 billion net short, which is funded overnight. Throughput passes 43.6% by 12:00, 75.4% by 15:00 and 96.9% by 17:00; these are compared with the targets in the parameter schedule.

## Parameters

The calibrated parameters are the maximum usage limit, the early-warning level, the operational alert level, the minimum collateral pre-positioned with the central bank, the throughput targets by time of day and the on-time target for time-specific obligations. Current values are in the *Intraday Liquidity Monitoring: Parameter Schedule*; the limits are also in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Treasury Operations owns the method. Sounding Line is the system of record, and the duty manager reviews the position against the alert levels throughout the day. Lynx Gateway settlement records are reconciled to Sounding Line at close and breaks are cleared before the daily report goes to the Head of Liquidity Management. Monthly peak usage by payment system is reported to ALCO. The monitoring build is governed by the *Intraday Liquidity Monitoring: Programme Charter*.

## Regulatory basis

Intraday liquidity monitoring follows the Basel Committee's monitoring tools for intraday liquidity risk, which OSFI applies through its Liquidity Adequacy Requirements and its *Liquidity Principles* guideline (B-6). Participation rules for Lynx are set by Payments Canada.

## Related documents

*Intraday Liquidity Monitoring: Programme Charter*, *Treasury Operations: Operating Procedure*, *Liquidity and Funding Risk Policy*, *Liquidity Coverage Ratio Calculation*.
