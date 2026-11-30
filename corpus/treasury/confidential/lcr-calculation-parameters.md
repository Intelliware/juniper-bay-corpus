---
title: "Liquidity Coverage Ratio Calculation: Parameter Schedule"
id: lcr-calculation-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Liquidity Management"
version: "2.0"
effective: 2026-05-01
review: 2027-05-01
summary: "Current management limits, triggers, overlay and composition cap used with the LCR methodology, with a worked example."
systems: [treasury-ops, tributary, ledgerline]
policies: [liquidity-risk-policy]
refers_to: [lcr-calculation, liquidity-risk-policy-limits-schedule]
related: [liquidity-risk-policy, alco-minutes-2026-09, recovery-plan-limits-schedule, risk-appetite-framework-limits-schedule, treasury-liquidity-management-procedure]
---

# Liquidity Coverage Ratio Calculation: Parameter Schedule

## Purpose

This schedule lists the calibrated values used with the *Liquidity Coverage Ratio Calculation* methodology. The limits and triggers repeat those in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*, which is the source of record for them; the management overlay, the Level 2 cap and the foreign currency minimum are set here. Each management limit is tighter than the Board floor in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule* and looser than the recovery indicators in the *Recovery Plan: Limits and Delegated Authorities Schedule*.

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Management LCR minimum | 118% | 2026-02-01 | 116% | Risk Committee of the Board | Keeps a clear margin above the Board floor through a month-end dip |
| Early-warning LCR | 124% | 2026-02-01 | 122% | ALCO | Gives Liquidity Management time to act before the limit |
| Contingency funding plan stage 1 trigger | 120% | 2026-02-01 | 119% | Risk Committee of the Board | Aligns the alert with the lowest level of the target operating band |
| Target LCR operating band | 124% to 135% | 2026-02-01 | 122% to 133% | ALCO | Balances safety against the carrying cost of excess HQLA |
| Foreign currency LCR, each significant currency | Minimum 105% | 2026-02-01 | 100% | ALCO | Protects against currency-specific funding stress |
| Management overlay on rate-sensitive retail deposit run-off | Add 3.5 percentage points | 2026-05-01 | Add 2.0 percentage points | ALCO | Rate-sensitive balances left faster in the 2026 lookback than the LAR rate implies |
| Internal cap on the Level 2 share of HQLA | 33.5% | 2026-05-01 | 36.0% | ALCO | Keeps the buffer more liquid than the regulatory 40% cap |
| Management HQLA floor | CAD 212 billion | 2026-02-01 | CAD 205 billion | Risk Committee of the Board | Reflects growth in outflow-bearing balances |

## How the levels are used

The overlay applies to the management view of the LCR only; the regulatory ratio filed with OSFI uses the public run-off rates. A move through the early-warning level is reported to ALCO at its next meeting. A move through the management minimum is reported to the Chief Financial Officer and the Chief Risk Officer the same day. Reaching the stage 1 trigger convenes the liquidity crisis group.

## Review triggers

The values are reviewed ahead of schedule when OSFI publishes a revised Liquidity Adequacy Requirements guideline, when the daily LCR averages below 126% for a calendar month, when the rate-sensitive overlay is exceeded by actual outflows in two consecutive quarters, or when ALCO changes the Board-approved risk appetite for liquidity.

## Worked example with current values

Liquidity Management compares a day's position with the schedule. Amounts are in CAD billions.

- HQLA: Level 1 of 118.0, Level 2A of 30.0 (25.5 after haircut) and Level 2B of 6.0 (3.0 after haircut). Total HQLA is 146.5. Level 2 is 28.5, which is 19.5% of HQLA, under the 33.5% internal cap.
- Regulatory net cash outflows are 118.4, of which rate-sensitive retail deposits contribute 7.2 (balance 36.0 at a run-off of 20%). The ratio is 146.5 / 118.4 = 123.7%.
- Management view: the overlay adds 3.5 percentage points to the 20% run-off, so the contribution becomes 36.0 × 23.5% = 8.46. Net cash outflows become 118.4 + 1.26 = 119.66, and the management LCR is 146.5 / 119.66 = 122.4%.
- Comparison: 122.4% is above the stage 1 trigger of 120% and the management minimum of 118%, but below the early-warning level of 124%. The Head of Liquidity Management is notified. To return to 124% the buffer needs 1.24 × 119.66 = CAD 148.4 billion of HQLA, about CAD 1.9 billion more.
