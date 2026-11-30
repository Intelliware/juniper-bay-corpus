---
title: "Daily VaR Production and Backtesting"
id: sop-daily-var-and-backtesting
division: risk
classification: internal
doc_type: sop
owner: "Head of Market Risk"
version: "3.4"
effective: 2026-03-02
review: 2027-03-02
summary: "How Market Risk produces the daily value at risk, checks the data, monitors limits and handles backtesting exceptions."
systems: [meridian-risk, crestline]
policies: [market-risk-policy, trading-limits-policy]
committees: [cm-risk-committee]
refers_to: [market-risk-var-and-es, market-risk-var-and-es-parameters]
related: [market-risk-policy, risk-market-risk-procedure, market-risk-policy-limits-schedule, cm-risk-committee-terms-of-reference]
---

# Daily VaR Production and Backtesting

## Purpose

To produce an independent, reliable trading book value at risk each business day before markets open, report it against limits, and test the model against actual profit and loss so Market Risk and the regulator can trust it.

## Scope

All trading desks booked in Crestline, including the foreign exchange books fed from Flux. Stressed VaR and expected shortfall follow the same data steps and are described in *Value at Risk, Stressed VaR and Expected Shortfall*. Banking book interest rate risk is out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Market Risk production analyst | Runs data checks, launches the run, publishes the report |
| Market Risk desk lead | Reviews desk-level results and explains movements to the desk head |
| Product Control | Provides the hypothetical and actual profit and loss |
| Head of Market Risk | Signs off breaches and escalations |
| Head of Capital Markets Risk, Capital Markets | Receives desk reports and acts on limit excesses |

## Trigger and frequency

Daily on each Canadian and US business day. The report is published by 07:30 ET. Backtesting is done daily; the traffic-light summary is produced quarterly.

## Before you start

You need access to Meridian, read access to Crestline positions and the market data snapshot approved by the Ticker data owners the previous evening.

## Procedure

1. The production analyst opens the overnight batch status in Meridian. If the Crestline position feed or the market data snapshot is missing, the analyst starts the late-data procedure in the exceptions section.
2. The analyst runs the data checks: position count against Crestline, stale price flags, missing risk factors and curve shape tests. Each failed check is recorded with its resolution.
3. The analyst reviews the risk factor time series for jumps. A large one-day move is checked against the source before it enters the history window.
4. The analyst launches the historical simulation. Meridian calculates VaR, stressed VaR and expected shortfall by desk, risk type and in aggregate.
5. The analyst compares each desk's VaR with the prior day and with its limit. Any change above the reasonableness band is explained by the desk lead from position changes or market moves.
6. The analyst publishes the report to the desk heads, Capital Markets Risk and the Head of Market Risk by the cut-off.
7. Limit monitoring: where VaR reaches the amber level, Meridian alerts the desk lead. Where it exceeds a limit, the analyst phones the desk head and starts the excess process in the *Market Risk Policy: Limits and Delegated Authorities Schedule*.
8. Product Control sends hypothetical and actual profit and loss for the previous day by 10:00 ET. The analyst loads both into Meridian.
9. Meridian flags a backtesting exception when the loss exceeds the previous day's VaR. The analyst opens an exception record naming the desk, the amount and the likely cause.
10. The desk lead classifies the exception: model deficiency, market event, position or data error. The Head of Market Risk reviews and signs the classification within the time set in the parameter schedule.
11. The analyst records the running count of exceptions on a 250-day window and tells Model Risk Management when a threshold in the *Value at Risk, Stressed VaR and Expected Shortfall: Parameter Schedule* is reached.

## Controls

- Daily data completeness report signed by the production analyst and reviewed by a second analyst.
- Independent source for the market data used in the run; price differences go to Product Control.
- Exception log reconciled to Product Control profit and loss each month.
- No change to the run configuration without a change ticket.

## Exceptions and escalation

Late or missing data: run on the previous day's data with a documented proxy, tell the desk heads and the Head of Market Risk by 08:00 ET, and rerun when data arrives. An unexplained limit excess is reported to the Chief Risk Officer the same day. Persistent exceptions are escalated to the Model Risk Committee.

## Records

Daily reports, check results, exception records and quarterly summaries are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Report published by 07:30 ET; percentage of runs needing data overrides; exceptions classified within the required time; backtesting summary delivered to the Capital Markets Risk Committee each quarter.

## Related documents

*Value at Risk, Stressed VaR and Expected Shortfall*; its parameter schedule; *Market Risk Policy*; *Daily Market Risk Limit Monitoring and Excess Escalation Procedure*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.3 | 2025-09-15 | Late data step added | Head of Market Risk |
| 3.4 | 2026-03-02 | Exception classification step reworded | Chief Risk Officer |
