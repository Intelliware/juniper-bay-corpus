---
title: "Interest Rate Risk in the Banking Book: EVE and NII"
id: irrbb-eve-and-nii
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Asset-Liability Management"
version: "3.2"
effective: 2026-02-02
review: 2027-02-02
summary: "How Juniper Bay measures economic value of equity and 12-month net interest income sensitivity under the six standard shock scenarios."
systems: [keystone-alm]
policies: [irrbb-policy]
refers_to: [irrbb-eve-and-nii-parameters, irrbb-policy-limits-schedule]
related: [irrbb-policy, mortgage-prepayment-model, non-maturity-deposit-model, osfi-b12-compliance-mapping, treasury-asset-liability-management-procedure]
---

# Interest Rate Risk in the Banking Book: EVE and NII

## Purpose and scope

Interest rate risk in the banking book (IRRBB) is the risk that changes in rates reduce the value or the earnings of positions that are not held for trading, mainly loans, deposits, securities held for liquidity and the swaps that hedge them. This methodology explains how Keystone measures two views of it: the change in economic value of equity (EVE) and the change in 12-month net interest income (NII). It covers all banking book positions in Canadian and US dollars and other currencies in aggregate, and is used by Asset-Liability Management, ALCO and Liquidity and IRRBB Oversight in Risk Management. Behavioural assumptions are described in *Mortgage Prepayment Behavioural Model* and *Non-Maturity Deposit Replicating Portfolio*. Limits and caps are in the *Interest Rate Risk in the Banking Book: EVE and NII: Parameter Schedule*.

## Formula

Step 1. Economic value of equity, excluding equity capital itself:

```text
EVE        = sum over t of CF_t x DF_t        (assets minus liabilities, behavioural cash flows)
Delta EVE  = EVE(shocked) - EVE(base)
```

Step 2. The six supervisory shocks. For a tenor t in years, with S_p, S_s and S_l the parallel, short and long shock sizes in basis points:

```text
Short(t)   = S_s x exp(-t / 4)
Long(t)    = S_l x ( 1 - exp(-t / 4) )
1 Parallel up      = +S_p                    2 Parallel down  = -S_p
3 Steepener        = -0.65 x |Short(t)| + 0.9 x |Long(t)|
4 Flattener        = +0.8 x |Short(t)| - 0.6 x |Long(t)|
5 Short rates up   = +Short(t)               6 Short rates down = -Short(t)
```

For Canadian dollars the shock sizes are 200 basis points parallel, 300 short and 150 long. Shocked rates are floored at an overnight level of −150 basis points, rising by 3 basis points a year of tenor to zero at 50 years.

Step 3. The outlier test, which uses the worst of the six:

```text
Outlier measure = max over the six scenarios of ( - Delta EVE ) / Tier 1 capital
Supervisory outlier if the measure exceeds 15%
```

Step 4. Net interest income at risk over 12 months, constant balance sheet, for a repricing gap in each bucket:

```text
Delta NII = sum over buckets of Gap_k x shock x ( 12 - midpoint_k ) / 12
NII at risk % = Delta NII / baseline NII
```

Gap_k is repricing assets less repricing liabilities after behavioural assumptions, and midpoint_k is the middle of the bucket in months.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| CF_t | Behavioural cash flow at time t, principal and interest | CAD | Keystone, from Tidewater, Mooring Servicing and treasury positions |
| DF_t | Discount factor on the risk-free curve (CORRA OIS for CAD, SOFR for USD) | decimal | Keystone |
| S_p, S_s, S_l | Parallel, short and long shock sizes | basis points | Public supervisory calibration |
| Gap_k | Repricing gap in bucket k | CAD | Keystone |
| Tier 1 capital | Regulatory Tier 1 capital for the test | CAD | Plimsoll |

## Conventions

- EVE excludes equity capital but includes assets and liabilities that are not yet on the balance sheet only where they are firm commitments. Mortgage rate holds and pipeline are modelled using the prepayment methodology.
- Discounting is on a risk-free curve with commercial margins treated consistently on the asset and liability side.
- NII is measured on a constant balance sheet: maturing balances are replaced with like products at the then-current spread. Dynamic scenarios, in which volumes and mix change, are run in addition for planning.
- Non-maturity deposits follow the replicating portfolio and are slotted up to the supervisory caps on core share and average maturity. Fixed-rate mortgage prepayments use the conditional prepayment model.
- Equity capital has a modelled tenor, used for the management view of earnings but not in EVE.
- Results are produced monthly for ALCO and weekly for sensitivity reporting. The plus and minus 100 basis point parallel results are also produced for public disclosure.
- Rates are carried to four decimal places and EVE results are rounded to CAD one million, shown as a percentage of Tier 1 capital to two decimals.

## Worked example

Illustrative values, not current parameters. A small banking book slice has net cash flows by tenor in CAD millions. The base curve is flat at 3.00%.

| Tenor (years) | Asset cash flows | Liability cash flows | Short shock | Long shock |
|---|---|---|---|---|
| 0.5 | 9,000 | 21,000 | 264.7 | 17.6 |
| 1 | 7,500 | 6,000 | 233.6 | 33.2 |
| 2 | 8,200 | 3,800 | 182.0 | 59.0 |
| 3 | 6,800 | 2,400 | 141.7 | 79.1 |
| 5 | 5,200 | 1,800 | 86.0 | 107.0 |
| 7 | 2,600 | 300 | 52.1 | 123.9 |
| 10 | 1,500 | 100 | 24.6 | 137.7 |

Base EVE is CAD 3,651 million. Revaluing under each scenario, with Tier 1 capital of CAD 22,500 million for the book:

| Scenario | Change in EVE (CAD million) | As % of Tier 1 |
|---|---|---|
| Parallel up | −983 | −4.37% |
| Parallel down | +1,125 | +5.00% |
| Steepener | −252 | −1.12% |
| Flattener | +28 | +0.13% |
| Short rates up | −397 | −1.76% |
| Short rates down | +419 | +1.86% |

The worst case is parallel up at 4.37% of Tier 1, well inside the 15% outlier test. No shocked rate reaches the floor.

For NII, with repricing gaps of +4,200 in the 0 to 3 month bucket, −800 in 3 to 6 months and −1,500 in 6 to 12 months, and baseline NII of CAD 1,180 million, a 100 basis point parallel rise gives 0.01 × (4,200 × 0.875 − 800 × 0.625 − 1,500 × 0.25) = CAD 28.0 million, or 2.37% of baseline NII.

## Parameters

The calibrated parameters are the EVE and NII limits and early-warning levels, the DV01 limits, the behavioural assumption caps and the modelled tenor of equity. Current values are in the *Interest Rate Risk in the Banking Book: EVE and NII: Parameter Schedule*; the sensitivity limits and behavioural caps are also in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*. The shock sizes are public regulatory values.

## Controls and governance

The Head of Asset-Liability Management owns the method. Keystone cash flows are reconciled to Anchor and Ledgerline monthly. Behavioural models are validated by Model Risk Management under the *Model Risk Management Policy*, and ALCO approves assumption changes. Liquidity and IRRBB Oversight recalculates the supervisory shocks every quarter, and differences above its tolerance go to the Chief Risk Officer. The Keystone replacement is described in the *IRRBB Model Replacement: Programme Charter*.

## Regulatory basis

OSFI Guideline B-12 requires both economic value and earnings measures, the standard shock scenarios, validated behavioural assumptions and disclosure, in line with the Basel Committee's IRRBB standards. The supervisory outlier test is 15% of Tier 1 capital.

## Related documents

*Interest Rate Risk in the Banking Book Policy*, *Mortgage Prepayment Behavioural Model*, *Non-Maturity Deposit Replicating Portfolio*, *OSFI B-12 Compliance Mapping*.
