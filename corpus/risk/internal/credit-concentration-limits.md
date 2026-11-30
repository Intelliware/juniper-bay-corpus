---
title: "Credit Concentration Measurement"
id: credit-concentration-limits
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Wholesale Credit Risk"
version: "2.1"
effective: 2026-04-01
review: 2027-04-01
summary: "How Juniper Bay measures single-name, sector and geographic credit concentration, including connected groups, risk mitigation, the Herfindahl-Hirschman index and limit utilization."
systems: [riskrate, meridian-risk]
policies: [credit-risk-policy, risk-appetite-framework]
refers_to: [credit-concentration-limits-parameters]
related: [sop-credit-concentration-reporting, credit-risk-policy-limits-schedule, wholesale-credit-policy-limits-schedule, risk-appetite-framework-limits-schedule, risk-wholesale-credit-risk-procedure]
---

# Credit Concentration Measurement

## Purpose and scope

This methodology explains how Wholesale Credit Risk measures credit concentration so that limits in the *Credit Risk Policy* and the Board's *Risk Appetite Framework* can be monitored. It covers exposure to single borrowers and connected groups, to industry sectors, and to countries and provinces. Meridian calculates the measures daily for single names and monthly for sectors and geography, using exposures from RiskRate. The Senior Credit Committee and the Enterprise Risk Committee use the results to approve new exposure and to decide when to restrict growth.

## Formula

```text
Step 1  Group exposure:   Exposure_g = Σ over connected counterparties in group g of ( drawn + CCF × undrawn + derivatives EAD + securities financing exposure )
Step 2  Net of mitigation: Exposure_g (net) = Exposure_g − eligible collateral value after haircuts − eligible guarantees from excluded counterparties
Step 3  Single-name ratio: Ratio_g = Exposure_g (net) / Tier 1 capital
Step 4  Sector share:      Share_k = Σ exposure of sector k / total gross loans   (or total wholesale exposure, as the limit specifies)
Step 5  Utilization:       Utilization = Measure / Limit
Step 6  HHI:               HHI = Σ over sectors of ( Exposure_k / Σ exposure )^2  × 10,000
          Effective number of sectors = 10,000 / HHI
```

The regulatory limit on exposure to one counterparty or connected group is a percentage of Tier 1 capital, and exposures that reach a lower reporting percentage of Tier 1 are reported to OSFI. Both percentages are in OSFI's large exposure guideline (B-2) and are applied in Meridian alongside the internal limits.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Exposure_g | Group exposure after netting but before mitigation | CAD millions | Meridian |
| Tier 1 capital | Latest quarter-end Tier 1 capital, updated each quarter | CAD millions | Plimsoll |
| Share_k | Sector or geography share of the denominator | Decimal | Meridian |
| Rating | Borrower group rating on the 12-grade reporting scale | Grade | RiskRate |
| HHI | Herfindahl-Hirschman index of sector concentration | Index 0 to 10,000 | Calculated |

## Conventions

- Connected groups are formed when one borrower controls another, when borrowers are economically dependent (one provides more than half of the other's revenue or funding), or when a common guarantor supports both. Wholesale Credit Risk maintains the groups in RiskRate and reviews them quarterly.
- Sovereign and central bank exposures in the domestic currency are excluded from the single-name measure, as OSFI permits.
- A borrower is assigned to the sector of its main source of revenue; project finance follows the project's sector. A sector may be split when a group has substantial activity in two.
- Geography follows the country (or province for Canada) of the principal assets or the main source of repayment, not the borrower's head office.
- Tier 1 capital is the most recent reported quarter, so ratios can move without any change in exposure when capital is updated.
- Hold limits by borrower rating are applied to the gross exposure in the *Wholesale Credit Policy: Limits and Delegated Authorities Schedule*, not to the net figure.

## Worked example

Illustrative values, not current parameters. Tier 1 capital is CAD 60,000 million.

A connected group has gross exposure of 1,820 and holds eligible collateral worth 320 after haircuts. Net exposure = 1,820 − 320 = 1,500, so Ratio_g = 1,500 / 60,000 = 2.5%.

A sector view has seven sectors with shares of wholesale exposure of 31%, 22%, 17%, 12%, 8%, 6% and 4%. HHI = (0.31² + 0.22² + 0.17² + 0.12² + 0.08² + 0.06² + 0.04²) × 10,000 = 1,994. The effective number of sectors is 10,000 / 1,994 = 5.0.

Commercial real estate exposure of CAD 24,000 million on gross loans of CAD 400,000 million is a share of 6.0%. Against an illustrative limit of 6.5%, utilization is 92.3%.

## Parameters

The calibrated parameters are the single-name thresholds expressed as a share of Tier 1, sector and country limits that are not already in the credit policy schedule, the sublimit for weaker-rated exposure within a sector, the HHI thresholds, and the Alberta provincial ceiling. Current values are in the *Credit Concentration Measurement: Parameter Schedule*. The enterprise sector limits, the borrower group limits and the Board limits are in the *Credit Risk Policy: Limits and Delegated Authorities Schedule* and the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*; hold limits by rating are in the wholesale schedule.

## Controls and governance

The Head of Wholesale Credit Risk owns the method and reports concentration to the Enterprise Risk Committee monthly under *Monthly Credit Concentration Reporting*. Model Risk Management validates the group and sector mapping logic annually. Enterprise Risk checks the total of sector exposure against the general ledger each month, and any unmapped exposure over a small threshold is cleared within five business days. Breaches follow *Risk Appetite Limit Breach Escalation*.

## Regulatory basis

OSFI's large exposure guideline for domestic systemically important banks (B-2) sets the limit and reporting percentage for exposure to a counterparty or connected group, and the connected-group and mitigation rules. OSFI's expectations on credit risk management and the Basel concentration standards also apply. This document is not regulatory guidance.

## Related documents

*Monthly Credit Concentration Reporting*, *Risk Appetite Limit Breach Escalation*, *Credit Risk Policy*, *Wholesale Credit Policy*, *Risk Appetite Framework*.
