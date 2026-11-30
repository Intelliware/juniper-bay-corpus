---
title: "Dividend and Capital Distribution Capacity"
id: dividend-capacity
division: finance
classification: internal
doc_type: calculation-methodology
owner: "Chief Financial Officer"
version: "2.3"
effective: 2026-09-01
review: 2027-09-01
summary: "How Juniper Bay estimates the capital it generates each quarter, tests dividends against a payout ceiling and works out how much capital could be returned through share repurchases without breaching management capital levels."
systems: [capital-calc, ledgerline]
policies: [capital-management-policy]
refers_to: [dividend-capacity-parameters, capital-management-policy, capital-management-policy-limits-schedule]
related: [dividend-capacity-parameters, capital-management-policy, capital-management-policy-limits-schedule, financial-kpi-definitions, treasury-capital-management-overview]
---

# Dividend and Capital Distribution Capacity

## Purpose and scope

This methodology explains how Finance calculates the capital that Juniper Bay generates each quarter and how much of it can be paid out as dividends or share repurchases while the bank stays above its management capital levels. It supports the Chief Financial Officer's recommendation on the quarterly dividend, the annual capital plan and any proposal for a normal course issuer bid. Finance and Treasury use it together: Finance owns the earnings, dividend and payout inputs, and Treasury owns the capital levels, RWA forecasts and the regulatory process described in the *Capital Management Policy*. The management capital levels and the Board floors are confidential to Treasury and are held in *Capital Management Policy: Limits and Delegated Authorities Schedule*.

## Formula

```text
Step 1  Common dividends = Dividend per share x Common shares outstanding
Step 2  Capital required for growth = Change in RWA x Target CET1 ratio
Step 3  Capital generation (quarter) =
          Net income available to common
        - Common dividends
        - Capital required for growth
        +/- Other CET1 movements (deductions, OCI, share-based payments)
Step 4  Projected CET1 ratio = (Opening CET1 capital + Capital generation) / Closing RWA
Step 5  Payout ratio = Common dividends / Net income available to common
        Test: Payout ratio <= Planning payout ceiling
Step 6  Distribution capacity (buyback) =
          MAX(0, Projected CET1 capital - (Management level + Headroom) x Closing RWA)
        Quarterly repurchase = MIN(Distribution capacity x Tranche share, Approved programme remainder)
Step 7  CET1 impact of a repurchase (bp) = Repurchase / Closing RWA x 10,000
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Net income available to common | Net income less preferred dividends and distributions on other equity | CAD millions | Ledgerline |
| Dividend per share | Declared dividend for the quarter | CAD | Board resolution |
| Change in RWA | Forecast change in risk-weighted assets over the quarter | CAD millions | Plimsoll, Treasury forecast |
| Target CET1 ratio | CET1 ratio used to fund growth | % of RWA | Capital Management Policy schedule |
| Management level | Management operating level for CET1 | % of RWA | Capital Management Policy schedule |
| Headroom | Extra cushion required before capital is released | Percentage points | Parameter schedule |
| Tranche share | Share of capacity that may be used in one quarter | % | Parameter schedule |

## Conventions

- **Forecast horizon:** the calculation runs on the quarter ahead and is repeated for the next four quarters in the capital plan.
- **Dividends** are measured when declared. The public quarterly dividend and the annual increase are published in the earnings release and the *Investor Fact Sheet*.
- **Earnings basis:** the payout ratio in this document uses reported net income available to common, which matches the definition in *Financial Performance Measures*. The target payout in the Capital Management Policy is measured on the adjusted-earnings basis set out there.
- **Regulatory approval:** repurchases of shares need approval from OSFI and, for a normal course issuer bid, the exchange. The calculation only shows capacity and does not create authority.
- **Stress overlay:** capacity is reduced in the capital plan by any shortfall shown in the *Enterprise Stress Testing and Capital Projection* results.
- **Negative generation:** if generation is negative, capacity is zero and the dividend is tested against the payout ceiling and the headroom alone.
- **Rounding:** CAD millions to one decimal place, ratios to two decimal places, and basis points to one decimal.

## Worked example

Illustrative values, not current parameters, in CAD millions. Net income available to common for the quarter is 2,099 and the quarterly dividend is CAD 1.02 on 1,420.8 million shares. Opening RWA is 430,000 and is forecast to grow by 3,200. Opening CET1 is 13.20% of RWA. The illustrative target ratio for growth is 12.50%, the illustrative management level is 12.60%, the headroom is 0.40 percentage points and the tranche share is 35%.

1. Common dividends = 1.02 x 1,420.8 = 1,449.2.
2. Capital required for growth = 3,200 x 12.50% = 400.0.
3. Capital generation = 2,099 - 1,449.2 - 400.0 = 249.8.
4. Opening CET1 capital = 430,000 x 13.20% = 56,760.0. Projected CET1 capital = 57,009.8 on closing RWA of 433,200, so the projected ratio is 13.16%.
5. Payout ratio = 1,449.2 / 2,099 = 69.0%.
6. Distribution capacity = 57,009.8 - (12.60% + 0.40%) x 433,200 = 57,009.8 - 56,316.0 = 693.8. Using a 35% tranche, a repurchase of 242.8 could be made in the quarter. Its CET1 impact is 242.8 / 433,200 x 10,000 = 5.6 basis points, and the ratio after the repurchase would be 13.10%.

## Parameters

The calibrated parameters are the planning payout ceiling on the reported basis, the headroom above the management level required before capital is released, the tranche share and the limit on dividend growth. Current values are in the *Dividend and Capital Distribution Capacity: Parameter Schedule*. The target payout and the repurchase capacity approved for the year are held by Treasury.

## Controls and governance

The Chief Financial Officer owns the method and recommends dividends to the Board. The Asset-Liability Committee (ALCO) reviews each calculation before it is presented, and the Risk Committee of the Board reviews the capital plan and the stress results behind it. Finance and Treasury reconcile the projected CET1 to Plimsoll every quarter, and Internal Audit reviews the method every second year. Dividend and repurchase decisions are made by the Board, never by the calculation alone.

## Regulatory basis

OSFI's Capital Adequacy Requirements and its expectations for distributions of capital govern what may be paid out, and the Bank Act restricts dividends that would leave the bank in breach of capital or liquidity requirements. Disclosure of the dividend and any buyback follows Canadian securities rules and the *Disclosure Policy*.

## Related documents

*Capital Management Policy*, *Capital Management: Unit Overview*, *Financial Performance Measures*, *Capital and Liquidity Disclosure (Pillar 3 Summary)*, *Plimsoll System Overview*.
