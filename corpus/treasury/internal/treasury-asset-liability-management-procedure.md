---
title: "Asset-Liability Management: Operating Procedure"
id: treasury-asset-liability-management-procedure
division: treasury
classification: internal
doc_type: procedure
owner: "Head of Asset-Liability Management"
version: "2.2"
effective: 2026-03-01
review: 2027-03-01
summary: "Daily and monthly steps for measuring, reporting and escalating interest rate risk in the banking book."
systems: [keystone-alm, tributary, treasury-ops, meridian-risk]
policies: [irrbb-policy, model-risk-policy]
related: [treasury-asset-liability-management-overview, irrbb-policy, osfi-b12-compliance-mapping, alco-terms-of-reference, risk-liquidity-and-irrbb-oversight-procedure]
---

# Asset-Liability Management: Operating Procedure

## Purpose and scope

This procedure sets out how Asset-Liability Management runs the daily and monthly interest rate risk process. It applies to the Sensitivity Analytics, Behavioural Modelling and Hedging and Execution teams. The limits themselves are in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*.

## Daily steps

1. **Check data loads.** By 7:30 a.m. the Sensitivity Analytics analyst confirms that the Tributary feeds for deposits, loans, mortgages and investment positions loaded to Keystone. Missing feeds are raised with the Data and Analytics operations desk and the Head of ALM is told if they are not fixed by 9:00 a.m.
2. **Run sensitivity.** Run the daily economic value and net interest income sensitivity. Compare against the previous day; investigate any movement over the unit's tolerance.
3. **Check utilization.** Compare results to each limit and early-warning level. Record status (green, amber, red) in the daily log.
4. **Escalate.** Amber is reported to the Head of ALM the same day. A limit breach is reported at once to the Head of ALM and the Group Treasurer, who notify the Chief Financial Officer and the Chief Risk Officer.
5. **Hedge.** Hedging and Execution proposes trades to the Head of ALM. Each trade needs a ticket showing the exposure it addresses, the expected effect on each limit and the approver. Treasury Operations confirms and settles it in Sounding Line.
6. **Post-trade check.** Confirm the new position in Keystone and recalculate utilization.

## Monthly steps

1. Produce the ALCO pack: sensitivity results, utilization against limits, hedge programme summary and behavioural assumption backtests.
2. Reconcile Keystone positions to Anchor balances and to hedge confirmations.
3. Send the pack to Liquidity and IRRBB Oversight five business days before ALCO.
4. Record ALCO decisions and update the action log.

## Behavioural assumption changes

A change starts with a proposal from Behavioural Modelling, is validated by Model Risk Management under the *Model Risk Management Policy*, reviewed by Liquidity and IRRBB Oversight and approved at ALCO. The change is loaded in Keystone only after ALCO's decision is minuted.

## Temporary limit excess

If a business reason requires temporary excess of a limit, the Head of ALM submits a request to the approver named in the schedule. The request states the reason, size, duration and unwind plan. The excess is reported daily until closed.

## Records

Daily logs, hedge tickets and ALCO packs are retained under the *Records Management and Retention Policy*. Evidence of each step is kept in the unit's shared workspace.
