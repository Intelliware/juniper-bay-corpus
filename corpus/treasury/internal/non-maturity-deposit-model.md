---
title: "Non-Maturity Deposit Replicating Portfolio"
id: non-maturity-deposit-model
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Asset-Liability Management"
version: "3.0"
effective: 2026-04-01
review: 2027-04-01
summary: "How Juniper Bay splits non-maturity deposits into stable core and volatile balances, estimates deposit betas and builds a replicating portfolio of rolling tranches."
systems: [keystone-alm, tidewater]
policies: [irrbb-policy, ftp-policy, model-risk-policy]
refers_to: [non-maturity-deposit-model-parameters, irrbb-policy-limits-schedule]
related: [irrbb-eve-and-nii, funds-transfer-pricing, ftp-policy, model-risk-policy, treasury-asset-liability-management-procedure]
---

# Non-Maturity Deposit Replicating Portfolio

## Purpose and scope

Chequing and savings deposits have no contractual maturity, and clients can withdraw them at any time. Yet most of the balance stays for years and the rate paid moves only partly with market rates. This methodology explains how Keystone turns that behaviour into numbers: the share of each balance that is stable (core), how much the deposit rate follows the policy rate (the deposit beta), and a replicating portfolio of fixed-term assets that mimics the core balance. The results are used in *Interest Rate Risk in the Banking Book: EVE and NII* and in *Funds Transfer Pricing Methodology*. The model applies to retail chequing, retail savings, high-interest savings and business operating accounts held in Tidewater. Calibrated shares, betas and weights are in the *Non-Maturity Deposit Replicating Portfolio: Parameter Schedule*.

## Formula

Step 1. Core balance by a volatility floor. For a segment with a history of month-end balances, average A, sample standard deviation sigma, a confidence multiplier k and a holding horizon h in months:

```text
Core balance = A - k x sigma x sqrt(h)
Core share   = min( Core balance / A , regulatory cap on core share )
Non-core     = A x (1 - Core share), placed in the overnight bucket
```

Step 2. Deposit beta, the cumulative pass-through of the policy rate:

```text
Beta = ( deposit rate at end - deposit rate at start ) / ( policy rate at end - policy rate at start )
```

Betas are estimated separately for rising and falling rates and by lagged regression: the change in the deposit rate each month is regressed on the current and lagged changes in the policy rate, and the coefficients are summed.

Step 3. Replicating portfolio. The core balance is divided among tranches of tenor T_k with weights w_k that sum to 1. Each month 1/T_k of tranche k is reinvested at the current T_k swap rate, so the tranche yield is the T_k-month moving average of that rate:

```text
Core yield        = sum of w_k x MovingAverage(swap rate at tenor T_k over T_k months)
Average maturity  = sum of w_k x T_k / 12                       (in years)
Portfolio yield   = Core share x Core yield + (1 - Core share) x overnight rate
Margin            = Portfolio yield - deposit rate paid
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| A, sigma | Mean and standard deviation of month-end balances over the lookback | CAD | Tidewater, Keystone |
| k, h | Confidence multiplier and horizon | number, months | Parameter schedule |
| w_k, T_k | Tranche weight and tenor | decimal, months | Parameter schedule |
| Swap rate | CORRA OIS rate for the tenor | percent | Keystone |
| Deposit rate | Rate paid on the segment | percent | Tidewater |
| Beta | Pass-through of policy rate changes | decimal | Keystone estimation |

## Conventions

- The lookback for balances is 60 months, and segments are formed by product and client type. Accounts with a rate promotion are modelled as their own segment.
- Core share and average maturity are capped by the supervisory limits for each class in OSFI Guideline B-12: for retail transactional deposits the core share may not exceed 90% and the average maturity 5 years; for retail non-transactional deposits 70% and 4.5 years; and for wholesale deposits 50% and 4 years. Bank-specific average life caps, which are lower for some segments, are in the IRRBB limits schedule.
- Tranche weights are re-set quarterly and only for new reinvestment. Existing tranche positions run off through the ladder rather than being traded out.
- Rising-rate and falling-rate betas are separate because deposit rates are slower to fall than to rise in some segments.
- Replication is run by currency. US-dollar deposits use SOFR-based tranches.
- Yields are shown to two decimals as a percentage and margins in basis points to one decimal.

## Worked example

Illustrative values, not current parameters. A retail chequing segment has twelve month-end balances, in CAD millions, of 1,180, 1,040, 960, 1,120, 1,210, 1,005, 930, 1,150, 1,230, 1,060, 975 and 1,100. The average is 1,080 and the sample standard deviation is 100.84. Using an illustrative k of 1.65 and h of 3 months:

- Core balance = 1,080 − 1.65 × 100.84 × √3 = CAD 791.8 million, a core share of 73.3%. This is below the 90% supervisory cap, so it stands. Non-core is CAD 288.2 million, placed overnight.
- Illustrative tranches for the core: 25% at 1 month, 20% at 12 months, 30% at 36 months and 25% at 60 months, with moving-average swap yields of 2.25%, 2.48%, 2.69% and 2.86%. Core yield = 0.25 × 2.25 + 0.20 × 2.48 + 0.30 × 2.69 + 0.25 × 2.86 = 2.5805%. Average maturity of the core = (0.25 × 1 + 0.20 × 12 + 0.30 × 36 + 0.25 × 60) / 12 = 2.37 years.
- Portfolio yield = 0.7332 × 2.5805% + 0.2668 × 2.25% = 2.4923%. With an illustrative deposit rate of 0.35%, the margin is 2.4923% − 0.35% = 2.1423%, or 214.2 basis points. The average life of the whole segment is 0.7332 × 2.37 + 0.2668 / 12 = 1.76 years.
- Beta: over a cycle in which the policy rate rose from 2.25% to 4.25% the deposit rate rose from 0.10% to 0.55%, so beta = 0.45 / 2.00 = 0.225.

## Parameters

The calibrated parameters are the confidence multiplier and horizon, the core share caps by segment, the betas by segment and direction, and the tranche tenors and weights. Bank-specific average life caps are in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*. Current values for the other parameters are in the *Non-Maturity Deposit Replicating Portfolio: Parameter Schedule*.

## Controls and governance

The Head of Asset-Liability Management owns the model. It is a Tier 1 model under the *Model Risk Management Policy* and is validated at least annually by Model Risk Management. ALCO approves assumptions, and the *Funds Transfer Pricing Policy* governs the use of the replicating portfolio for transfer rates. Margin stability is backtested every quarter, and Keystone recalculates beta each quarter for the Retail Pricing Committee.

## Regulatory basis

OSFI Guideline B-12 and the Basel Committee's IRRBB standards set the caps on core share and average maturity for non-maturity deposits and expect banks to document and validate behavioural assumptions. Guideline E-23 covers model risk management.

## Related documents

*Interest Rate Risk in the Banking Book: EVE and NII*, *Funds Transfer Pricing Methodology*, *Funds Transfer Pricing Policy*, *Model Risk Management Policy*.
