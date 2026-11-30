---
title: "Covered Bond Asset Coverage Test: Parameter Schedule"
id: covered-bond-asset-coverage-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Securitization"
version: "1.5"
effective: 2026-03-02
review: 2027-03-02
summary: "Current asset percentage, target over-collateralization, issuance planning headroom and cash minimum for the covered bond programme, with a worked example."
systems: [treasury-ops, mooring-servicing]
refers_to: [covered-bond-asset-coverage]
related: [alco-minutes-2026-05, alco-minutes-2026-09, treasury-business-plan-fy2027, liquidity-risk-policy-limits-schedule]
---

# Covered Bond Asset Coverage Test: Parameter Schedule

## Purpose

This schedule holds the calibrated values used with the *Covered Bond Asset Coverage Test* methodology. The LTV cap on loans in the pool and the arrears rule are programme requirements and are described in the methodology. ALCO approves each issuance within the programme; the FY2027 plan proposes additional covered bond capacity, which depends on these parameters holding.

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Asset percentage | 92.75% | 2026-03-02 | 93.5% | ALCO | Lowered to keep the test conservative as house price indexation fell in two regions |
| Target over-collateralization (pool true balance over covered bonds, minus 1) | 9.6% | 2026-03-02 | 9.0% | ALCO | Rating agency expectations for the programme's rating |
| Issuance planning headroom: AAA minus bonds, as a share of bonds outstanding | 2.5% | 2026-03-02 | 2.0% | ALCO | Leaves room for a month of index declines before the test is at risk |
| Minimum cash held in the programme accounts | CAD 35 million | 2026-03-02 | CAD 30 million | Head of Securitization | Covers coupon and fee payments for one period |

An asset percentage of 92.75% implies a maximum over-collateralization counted by the test of 1 / 0.9275 − 1 = 7.82%, before cash. The target over-collateralization is above that figure by design: the test is the hard constraint, and the target governs how much the bank is willing to issue.

## How the parameters are used

- Securitization runs the test each month end and on each issuance date. The programme may not issue a new series if the result after issuance would fall below the issuance planning headroom or if over-collateralization would fall below the target.
- A headroom below 2.5% is reported to the Group Treasurer on the day, and Securitization proposes a top-up of loans to the pool or a reduction in issuance.
- A cash balance below the minimum is topped up from the programme's revenue account by the next business day.
- The asset percentage is changed only by ALCO on the recommendation of the Head of Securitization after consulting Risk Management and the programme's rating agencies.

## Review triggers

The schedule is reviewed ahead of its date when the regional house price index falls by more than 5% in any region that holds more than 15% of the pool, when the share of loans in arrears for more than 30 days in the pool exceeds 0.60%, when the housing agency revises the programme guide, or when a rating agency changes its approach. ALCO approves changes.

## Worked example with current values

The pool has a true balance of CAD 7,200 million, all performing, with every loan below the 80% LTV cap. The programme accounts hold cash of CAD 55 million, and covered bonds outstanding are CAD 6,100 million.

- A = min(7,200 × 100%, 0.9275 × 7,200) = 6,678.0, so AAA = 6,678.0 + 55.0 = 6,733.0. Headroom is 6,733.0 − 6,100.0 = 633.0, which is 10.4% of bonds, above the 2.5% planning level.
- Over-collateralization is 7,200 / 6,100 − 1 = 18.03%, above the 9.6% target.
- Maximum bonds supported by the target over-collateralization are 7,200 / 1.096 = 6,569.3. This is lower than the 6,733.0 supported by the test, so the target is the binding constraint on issuance. The most that could be added is 469.3.
- An issuance of CAD 450 million would take bonds to 6,550.0, with over-collateralization of 9.92% and ACT headroom of 183.0 (2.79% of bonds), above the 2.5% planning level. An issuance of CAD 500 million would breach the target.
