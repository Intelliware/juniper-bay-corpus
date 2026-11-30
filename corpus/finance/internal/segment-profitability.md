---
title: "Segment Profitability and Attributed Capital"
id: segment-profitability
division: finance
classification: internal
doc_type: calculation-methodology
owner: "Head of Management Reporting"
version: "2.5"
effective: 2026-11-01
review: 2027-11-01
summary: "How Juniper Bay calculates segment net income after funds transfer pricing, credit losses, allocated costs and tax, attributes common equity to segments, and measures return on equity, economic profit and efficiency."
systems: [ledgerline, capital-calc, keystone-alm]
policies: [capital-management-policy]
refers_to: [segment-profitability-parameters, cost-allocation, capital-management-policy]
related: [segment-profitability-parameters, cost-allocation, financial-kpi-definitions, capital-management-policy, finance-financial-planning-and-analysis-overview]
---

# Segment Profitability and Attributed Capital

## Purpose and scope

This methodology explains how Management Reporting builds the results of each business segment that the Executive Committee reviews and that the public earnings releases summarise: Personal Banking, Business and Commercial Banking, Wealth Management, Insurance, Payments, Capital Markets, and Corporate and Other. It covers segment net income, the capital attributed to each segment, return on equity, economic profit and the efficiency ratio, and the adjusted measures used alongside reported results. Segment heads, the Chief Financial Officer and the Board's Audit Committee rely on it, and Treasury uses the attributed capital to set return hurdles. The treatment of shared costs is in *Cost Allocation to Business Segments*, and public definitions of the group measures are in *Financial Performance Measures*.

## Formula

```text
Step 1  Net revenue = Net interest income after funds transfer pricing (FTP)
                      + Non-interest income
Step 2  Pre-tax income = Net revenue - Provision for credit losses
                         - Non-interest expense (direct + allocated)
Step 3  Segment tax = Pre-tax income x Segment tax rate
        Net income = Pre-tax income - Segment tax
        Net income available to common = Net income - Preferred dividends allocated
Step 4  Attributed common equity = RWA x Capital attribution rate
                                   + Goodwill and intangibles
                                   + Other risk-based capital (non-RWA risks)
Step 5  Return on attributed equity = Net income available to common / Average attributed equity
Step 6  Economic profit = Net income available to common
                          - Cost of equity x Average attributed equity
Step 7  Efficiency ratio = Non-interest expense / Net revenue
Step 8  Adjusted result = Reported net income + After-tax items of note
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| FTP charge or credit | Matched-maturity cost of funds and liquidity premium on loans and deposits | CAD | Keystone, under the Funds Transfer Pricing Policy |
| Provision for credit losses | Impairment charge on loans and commitments | CAD | Anchor, from the expected credit loss engine |
| Allocated expense | Shared costs charged to the segment | CAD | Ledgerline, from the cost allocation run |
| RWA | Risk-weighted assets for credit, market and operational risk | CAD | Plimsoll |
| Capital attribution rate | Share of RWA attributed as common equity | % | Parameter schedule |
| Cost of equity | Return required by shareholders | % per year | Parameter schedule |
| Segment tax rate | Tax rate applied to the segment | % | Tax |
| Items of note | Items excluded from adjusted results and disclosed | CAD | Disclosure Committee |

## Conventions

- **Averages:** equity and RWA are averages of month-end balances over the period. A quarterly return is annualised by multiplying by 4, and the year is the average of the thirteen month-end points.
- **Taxable equivalent basis:** segment revenue and tax for Capital Markets include a gross-up of tax-exempt dividend and interest income to a taxable equivalent. The gross-up is reversed in Corporate and Other so that the group total equals reported results.
- **Funds transfer pricing:** every loan is charged and every deposit is credited at the matched-maturity rate. Treasury and mismatch residuals stay in Corporate and Other and are not pushed to segments.
- **Unallocated items:** unallocated corporate cost, treasury residuals and unrelated eliminations stay in Corporate and Other. Results of the other segments plus Corporate and Other equal the consolidated results.
- **Capital attribution:** the attributed equity of all segments is reconciled monthly to total common equity, and any difference is reported in Corporate and Other.
- **Adjusted results** exclude only items of note approved by the Disclosure Committee, are reported after tax and are always reconciled to reported results. Adjusted measures are non-GAAP and are labelled as such in external reporting.
- **Rounding:** percentages are shown to one decimal place for efficiency and two for return on equity.

## Worked example

Illustrative values, not current parameters, in CAD millions for a quarter. A segment has net interest income after FTP of 2,600 and non-interest income of 1,400, a provision for credit losses of 210 and non-interest expense of 2,000 including allocations. The segment tax rate is 25.5% and preferred dividends allocated are 12. Average RWA is 92,000, the illustrative attribution rate is 11.0%, goodwill and intangibles are 1,500 and the illustrative cost of equity is 9.5%.

1. Net revenue = 2,600 + 1,400 = 4,000.
2. Pre-tax income = 4,000 - 210 - 2,000 = 1,790. Tax = 1,790 x 25.5% = 456.45. Net income = 1,333.55, and net income available to common = 1,333.55 - 12 = 1,321.55.
3. Attributed equity = 92,000 x 11.0% + 1,500 = 11,620.
4. Return on attributed equity = 1,321.55 / 11,620 = 11.37%. Economic profit = 1,321.55 - 9.5% x 11,620 = 1,321.55 - 1,103.90 = 217.65.
5. Efficiency ratio = 2,000 / 4,000 = 50.0%.
6. If the expense includes a restructuring charge of 60 that is approved as an item of note, the after-tax amount is 60 x (1 - 0.255) = 44.70, adjusted net income is 1,378.25, adjusted return on equity is (1,378.25 - 12) / 11,620 = 11.76% and the adjusted efficiency ratio is 1,940 / 4,000 = 48.5%.

## Parameters

The calibrated parameters are the capital attribution rate, the cost of equity, the rate for other risk-based capital and the segment tax rates. Current values are in the *Segment Profitability and Attributed Capital: Parameter Schedule*. The group's return hurdle for allocation decisions is set under the *Capital Management Policy*.

## Controls and governance

The Head of Management Reporting owns the method. The Chief Financial Officer approves the attribution rate and cost of equity each year after review by the Asset-Liability Committee (ALCO), and the Board's Audit Committee reviews the segment disclosures each quarter. Management Reporting reconciles segment results to Ledgerline and the consolidated financial statements every month, and Treasury confirms RWA from Plimsoll. Changes to segment definitions or attribution apply from the start of a fiscal year, and prior periods are restated for comparison. Internal Audit tests the method every second year.

## Regulatory basis

IFRS 8 Operating Segments requires segment results to follow how management reviews them. Disclosure of non-GAAP and other financial measures follows Canadian securities rules, and capital terms follow OSFI's Capital Adequacy Requirements. The Disclosure Policy governs the content of results releases.

## Related documents

*Cost Allocation to Business Segments*, *Financial Performance Measures*, *Capital Management Policy*, *Plimsoll System Overview* and *Capital Management: Unit Overview*.
