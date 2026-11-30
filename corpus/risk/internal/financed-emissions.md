---
title: "Financed Emissions Calculation"
id: financed-emissions
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Climate and Environmental Risk"
version: "2.0"
effective: 2026-03-02
review: 2027-03-02
summary: "How Juniper Bay attributes borrower greenhouse gas emissions to its loans, scores data quality, calculates portfolio intensities and measures progress against sector targets."
systems: [esg-data, riskrate]
policies: [climate-risk-policy]
refers_to: [financed-emissions-parameters]
related: [sop-climate-scenario-exercise, climate-risk-policy-limits-schedule, osfi-b15-compliance-mapping, esg-data-system-overview, risk-climate-and-environmental-risk-procedure]
---

# Financed Emissions Calculation

## Purpose and scope

This methodology explains how Climate and Environmental Risk calculates the greenhouse gas emissions that Juniper Bay finances through its lending, and how it measures the portfolio against sector targets. It covers corporate and commercial loans, commercial real estate and residential mortgages. The results support the annual climate disclosure, the climate risk appetite limits and the transition plan, and Sustainability and the Disclosure Committee use only the figures that the *Climate Risk Management Policy* marks as publishable. Greenwater holds emissions data, and RiskRate supplies exposures and sector codes. The method follows the industry carbon accounting standard for financial institutions (PCAF).

## Formula

```text
Step 1  Attribution factor:   Corporate (listed):       AF = Outstanding / EVIC,  EVIC = market value of equity + book value of debt, including cash
                              Corporate (private):      AF = Outstanding / (total equity + total debt)
                              Residential mortgage:     AF = Outstanding / Property value at origination
                              Commercial real estate:   AF = Outstanding / Property value at origination
          AF is capped at 100%.
Step 2  Financed emissions:   FE_i = AF_i × Emissions_i              (tCO2e, borrower scope 1 and 2, plus scope 3 for the sectors named in the schedule)
Step 3  Portfolio total:      FE = Σ FE_i
Step 4  Economic intensity:   FE / Σ Outstanding                    (tCO2e per CAD million financed)
Step 5  WACI:                 WACI = Σ ( Outstanding_i / Σ Outstanding ) × ( Emissions_i / Revenue_i )     (tCO2e per CAD million of revenue)
Step 6  Data quality score:   DQS = Σ ( Outstanding_i × DQ_i ) / Σ Outstanding,   DQ_i = 1 (verified) to 5 (estimated from sector averages)
Step 7  Progress:             Progress = 1 − ( Intensity_now / Intensity_baseline );   compared with the milestone for the year
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Outstanding | Drawn balance at the reference date | CAD millions | RiskRate |
| EVIC | Enterprise value including cash | CAD millions | Greenwater, market data |
| Emissions | Borrower emissions for the reporting year | tCO2e | Greenwater |
| Revenue | Borrower revenue for the same year | CAD millions | Greenwater |
| DQ | Data quality score on the 1 to 5 scale | Score | Greenwater |
| Property value | Appraised value at origination | CAD | Property data |

## Conventions

- Reference date is the fiscal year end, October 31. Emissions are for the borrower's latest reported year, which can lag by up to a year, and the lag is disclosed.
- Where a borrower reports no emissions the estimate uses the sector average intensity times revenue and is scored 4 or 5.
- Outstanding includes only drawn amounts. Undrawn commitments are reported separately and excluded from attribution.
- Mortgage emissions come from property energy use per square metre and the floor area, or from the regional average when the property is not matched.
- Scope 3 is included only for sectors whose use-phase emissions dominate; the sector list is in the schedule. Scope 3 is shown separately so that it does not double-count.
- Amounts are in CAD. Emissions are in tonnes of carbon dioxide equivalent, rounded to the nearest tonne at borrower level.
- Sector classification follows RiskRate; a borrower with a split activity is allocated by revenue share.

## Worked example

Illustrative values, not current parameters. CAD millions and tCO2e.

1. A listed borrower has outstanding 120, EVIC 3,500 and emissions 410,000. AF = 120 / 3,500 = 3.4286%. FE = 14,057.1.
2. A private borrower has outstanding 60 and total equity plus debt of 800. AF = 7.5%. Emissions 95,000, so FE = 7,125.0.
3. A mortgage has outstanding 0.32 and a property value of 0.64 at origination. AF = 50%. Property emissions are 4.8 tCO2e, so FE = 2.4.
4. FE = 14,057.1 + 7,125.0 + 2.4 = 21,184.5 tCO2e on outstanding of 180.32, an economic intensity of 117.5 tCO2e per CAD million.
5. Data quality scores of 2, 3 and 4 give DQS = (120 × 2 + 60 × 3 + 0.32 × 4) / 180.32 = 2.34.
6. WACI for the two corporate borrowers: revenues are 2,000 and 300, so intensities are 205.0 and 316.7 tCO2e per CAD million of revenue; weights are 66.7% and 33.3%; WACI = 242.2.

## Parameters

The calibrated parameters are the sector intensity targets, their baselines and interim milestones, the sectors where scope 3 is included, and the data quality and coverage targets. Current values are in the *Financed Emissions Calculation: Parameter Schedule*. The oil and gas intensity reduction target and the exposure limits for high-carbon sectors are in the *Climate Risk Management Policy: Limits and Delegated Authorities Schedule*; the schedule here gives the milestones and baselines that make them measurable.

## Controls and governance

The Head of Climate and Environmental Risk owns the method. The Enterprise Risk Committee approves the targets and the Risk Committee of the Board approves the pathway. Climate and Environmental Risk reconciles Greenwater exposures to the general ledger each year-end and a second reviewer re-performs a sample of attributions. Data quality exceptions are tracked and improved through borrower engagement. Disclosed figures follow the *Disclosure Policy* and are assured under the *Sustainability and Climate Disclosure Policy*.

## Regulatory basis

OSFI's climate risk management guideline (B-15) expects the bank to measure and disclose climate-related financial risk, including emissions metrics, and to use scenario analysis. Canadian securities and sustainability reporting standards apply to the public disclosure. This document is not regulatory guidance.

## Related documents

*Climate Scenario Analysis Exercise*, *Climate Risk Management Policy*, *Greenwater System Overview*, *Sustainability and Climate Disclosure Policy*.
