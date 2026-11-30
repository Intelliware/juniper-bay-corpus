---
title: "Interest Rate Risk in the Banking Book: EVE and NII: Parameter Schedule"
id: irrbb-eve-and-nii-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Asset-Liability Management"
version: "2.3"
effective: 2026-02-02
review: 2027-02-02
summary: "Current EVE and NII limits, early-warning levels, DV01 limits, behavioural caps and equity tenor, with a worked example."
systems: [keystone-alm]
policies: [irrbb-policy]
refers_to: [irrbb-eve-and-nii, irrbb-policy-limits-schedule]
related: [irrbb-policy, risk-appetite-framework-limits-schedule, alco-minutes-2026-09, irrbb-model-replacement-status-report, treasury-asset-liability-management-procedure]
---

# Interest Rate Risk in the Banking Book: EVE and NII: Parameter Schedule

## Purpose

This schedule holds the calibrated values used with the *Interest Rate Risk in the Banking Book: EVE and NII* methodology. The sensitivity limits and behavioural caps repeat those in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*, which is the source of record. The additional values in the last table are set here. The Board limits are in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule* and are looser than those below.

## Sensitivity limits

| Measure | Management limit | Early warning | Effective | Previous limit | Approved by |
|---|---|---|---|---|---|
| EVE decline, worst of the six supervisory shocks | 9.2% of Tier 1 capital | 8.0% of Tier 1 capital | 2026-02-01 | 9.5% of Tier 1 capital | Risk Committee of the Board |
| 12-month NII at risk, 100 basis point parallel shock | 2.9% of baseline net interest income | 2.5% | 2026-02-01 | 3.0% | Risk Committee of the Board |
| 12-month NII at risk, supervisory steepener | 3.3% of baseline net interest income | 2.9% | 2026-02-01 | 3.5% | Risk Committee of the Board |
| Parallel DV01 | CAD 40.5 million | CAD 35 million | 2026-02-01 | CAD 38 million | ALCO |
| Single key-rate DV01 bucket | CAD 17.5 million | CAD 15 million | 2026-02-01 | CAD 16 million | ALCO |

A move through an early-warning level requires a written hedging plan within five business days. ALCO may allow a temporary excess of up to 110% of a limit for 20 business days.

## Behavioural caps

| Assumption | Cap | Effective | Previous cap |
|---|---|---|---|
| Average life of non-maturity chequing balances | 4.8 years | 2026-02-01 | 4.5 years |
| Average life of non-maturity savings balances | 3.1 years | 2026-02-01 | 3.0 years |
| Fixed-rate mortgage prepayment, annual conditional prepayment rate floor | 7.5% | 2026-02-01 | 7.0% |
| Term deposit early redemption floor | 2.5% of balances a year | 2026-02-01 | 2.0% |

## Additional parameters set here

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Modelled tenor of equity capital, management view of earnings | 3.5 years | 2026-02-02 | 3.0 years | ALCO | Matches the structural hedge programme |
| 12-month NII at risk, short rates down shock | 3.1% of baseline net interest income | 2026-02-02 | 3.2% | Risk Committee of the Board | Completes the earnings limits across the shock set |
| Early warning on second-year (months 13 to 24) NII at risk, 100 basis point parallel | 3.6% of baseline net interest income | 2026-02-02 | Not in force | ALCO | Earnings effects of hedges roll off after year one |

## Review triggers

The values are reviewed early when OSFI changes the B-12 guideline or shock calibration, when the Keystone replacement goes live (planned for the third quarter of FY2027), when a behavioural model is recalibrated outside its caps, or when ALCO changes the hedging strategy. Limits need Risk Committee of the Board approval. Caps and the equity tenor need ALCO approval after validation by Model Risk Management.

## Worked example with current values

Using the illustrative book from the methodology, the worst EVE result is a decline of 4.37% of Tier 1 capital (parallel up), and the 100 basis point parallel NII at risk is 2.37% of baseline.

- EVE: 4.37% is 47.5% of the 9.2% limit and well below the 8.0% early-warning level.
- NII: 2.37% is 81.8% of the 2.9% limit, just under the 2.5% early-warning level, with 0.13 percentage points of headroom to it.
- For a different book with a worst-case EVE decline of CAD 1,830 million against Tier 1 capital of CAD 20,800 million, the decline is 8.80% of Tier 1 capital. That is above the 8.0% early-warning level and below the 9.2% limit, so a written hedging plan is due within five business days.
