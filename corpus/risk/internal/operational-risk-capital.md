---
title: "Operational Risk Capital: Standardized Approach"
id: operational-risk-capital
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Operational Risk"
version: "2.2"
effective: 2026-02-02
review: 2027-02-02
summary: "How Juniper Bay calculates operational risk capital from the business indicator, the marginal coefficients and the internal loss multiplier, and how the loss database feeds it."
systems: [oprisk-grc, capital-calc]
policies: [operational-risk-framework]
refers_to: [operational-risk-capital-parameters]
related: [sop-loss-event-capture, operational-risk-framework-limits-schedule, capital-ratio-calculation, risk-operational-risk-procedure, rcsa-risk-scoring]
---

# Operational Risk Capital: Standardized Approach

## Purpose and scope

This methodology explains how Operational Risk calculates the regulatory capital requirement for operational risk under the standardized approach in OSFI's *Capital Adequacy Requirements* (CAR), and how the internal buffer is added. It applies to the consolidated group. Bulwark holds the loss database, Plimsoll holds the financial statement inputs and the final calculation, and the *Regulatory Capital Ratio Calculation* uses the resulting risk-weighted assets.

## Formula

```text
Step 1  Business indicator:   BI = ILDC + SC + FC                     (each the average of the last three fiscal years)
          ILDC = min( |interest income − interest expense| ; 2.25% × interest-earning assets ) + dividend income
          SC   = max( other operating income ; other operating expense ) + max( fee income ; fee expense )
          FC   = |net trading book P&L| + |net banking book P&L|
Step 2  Business indicator component:
          BIC = 12% × BI up to CAD 1.5 billion
              + 15% × (BI between CAD 1.5 billion and CAD 45 billion)
              + 18% × (BI above CAD 45 billion)
Step 3  Loss component:       LC = 15 × average annual net operational losses over the last 10 years
Step 4  Internal loss multiplier:  ILM = ln( e − 1 + (LC / BIC)^0.8 )
Step 5  Capital:              ORC = BIC × ILM;   Operational risk RWA = 12.5 × ORC
Step 6  Internal capital:     Internal operational risk capital = ORC × (1 + buffer)
```

OSFI has not used the national discretion to set ILM equal to 1 for large banks, so the internal loss multiplier is calculated and can be below or above 1.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| BI | Business indicator, three-year average | CAD millions | Plimsoll, Ledgerline |
| BIC | Business indicator component | CAD millions | Calculated |
| LC | Loss component | CAD millions | Bulwark |
| ILM | Internal loss multiplier | Ratio | Calculated |
| ORC | Operational risk capital requirement | CAD millions | Calculated |
| Buffer | Internal capital add-on as a share of ORC | Percentage | Schedule |

## Conventions

- Fiscal years end October 31. Financial statement items come from the audited year-end ledger and are not restated for later reclassification.
- Net operational loss means gross loss less recoveries, including insurance recoveries once they are received. Timing losses that span fiscal years are counted in the year the loss is first recognized and the correcting entry is shown as a recovery in the year it settles.
- Losses are mapped to the seven Basel event types and to business lines. Related events from a common cause are grouped as one loss.
- The ten-year window rolls forward each quarter. A loss is excluded from the capital calculation only with OSFI approval.
- Acquired entities' losses are included from the acquisition date unless OSFI approves otherwise. Amounts are in CAD millions with one decimal.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD millions, averaged over three years, carried at full precision and shown rounded.

1. Interest-earning assets are 1,100,000. ILDC by year: 18,400, 19,430 and 19,960 (the interest margin is below the 2.25% cap each year, plus dividends of 400, 430 and 460). Average ILDC = 19,263.3.
2. SC by year: 11,900, 12,600 and 13,400. Average SC = 12,633.3.
3. FC by year: 2,400, 2,050 and 2,800. Average FC = 2,416.7.
4. BI = 19,263.3 + 12,633.3 + 2,416.7 = 34,313.3.
5. BIC = 0.12 × 1,500 + 0.15 × (34,313.3 − 1,500) = 180.0 + 4,922.0 = 5,102.0.
6. Average annual net losses over ten years are 118. LC = 15 × 118 = 1,770. LC / BIC = 0.3469, raised to 0.8 gives 0.4287, so ILM = ln(1.7183 + 0.4287) = 0.7641.
7. ORC = 5,102.0 × 0.7641 = 3,898.3 and operational risk RWA = 12.5 × 3,898.3 = 48,729.1.

If average losses had been 250 instead, ILM would be 0.9163, which shows how the loss history moves the multiplier.

## Parameters

The calibrated parameters are the internal buffer over regulatory operational risk capital, the internal loss capture threshold and the early warning on the multiplier. The marginal coefficients, the CAD 1.5 billion and CAD 45 billion thresholds and the loss window are set by OSFI. Current values are in the *Operational Risk Capital: Standardized Approach: Parameter Schedule*. Event reporting thresholds and the Board loss tolerance are in the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule* and the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Operational Risk owns the method. Operational Risk reconciles BI inputs to the audited statements each year, and Operational Risk reconciles Bulwark loss totals to Ledgerline monthly. Loss data quality is tested quarterly under *Operational Loss Event Capture*. Changes to the buffer go to the Enterprise Risk Committee and the Operational Risk Committee reviews the loss data. Internal Audit reviews the process every two years.

## Regulatory basis

OSFI's CAR chapter on operational risk sets the business indicator, the coefficients, the Canadian treatment of the internal loss multiplier, and the standards for loss data. OSFI's operational risk and resilience guideline (E-21) covers the broader framework. This document is not regulatory guidance.

## Related documents

*Operational Loss Event Capture*, *Risk and Control Self-Assessment Scoring*, *Regulatory Capital Ratio Calculation*, *Operational Risk Management Framework*.
