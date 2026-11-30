---
title: "Agricultural Borrowing Capacity"
id: agriculture-lending-capacity
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Agriculture and Agri-Food"
version: "1.5"
effective: 2026-02-16
review: 2027-02-16
summary: "How Agriculture and Agri-Food measures farm borrowing capacity from normalized multi-year cash flow, term debt coverage, working capital, land value and commodity price stress."
systems: [fathom]
products: [agri-lending]
policies: [wholesale-credit-policy]
refers_to: [agriculture-lending-capacity-parameters, agri-lending-pricing-and-parameters, sop-agriculture-annual-review]
related: [agri-lending-operating-guide, commercial-agriculture-and-agri-food-procedure, commercial-debt-service-coverage, agri-lending-product-sheet]
---

# Agricultural Borrowing Capacity

## Purpose and scope

This methodology explains how Juniper Bay measures a farm operation's capacity to carry debt. Farm income is volatile: yields, prices and weather swing results from one year to the next, so the method uses a multi-year average and stresses commodity prices. It applies to farm mortgages, term loans, equipment and capital leases and seasonal operating lines. Agriculture relationship managers, credit adjudicators and the annual review team rely on it. Other commercial borrowers use *Commercial Cash Flow and Debt Service Coverage*.

## Formula

**Step 1. Normalized net farm income.** Use the five most recent fiscal years. Drop the highest and lowest values and average the remaining three (an Olympic average).

```text
Normalized net farm income = (Sum of five years − Highest − Lowest) ÷ 3
```

**Step 2. Capacity to service term debt.**

```text
Cash available = Normalized net farm income + Non-farm income + Depreciation
                 + Interest on term debt and capital leases
                 − Family living withdrawals − Income taxes paid
Term debt and capital lease coverage = Cash available
                 ÷ Annual principal and interest on term debt and capital leases
```

**Step 3. Working capital.**

```text
Current ratio = Current assets ÷ Current liabilities
Working capital = Current assets − Current liabilities
```

**Step 4. Land value limit.**

```text
Land-secured loan limit = Advance rate × Appraised value of the land, by land class
```

**Step 5. Commodity price stress.** Reduce crop revenue by the larger of the crop price shock and the yield shock (they are not added), reduce livestock revenue by the livestock price shock, add the input cost increase, and recompute Step 2 with the stressed cash available.

```text
Stressed cash available = Cash available
                          − Crop revenue × larger of (Price shock, Yield shock)
                          − Livestock revenue × Livestock price shock
                          − Input costs × Input cost shock
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Net farm income | Income after expenses, before depreciation add-back, from farm financial statements or tax filings | CAD | Fathom spreads |
| Family living withdrawals | Owner draws, the greater of actual and the schedule minimum | CAD | Fathom |
| Appraised land value | Independent appraisal | CAD | Fathom, appraisal |
| Price, yield and input shocks | Percentage reductions or increases | % | Parameter schedule |

## Conventions

- Fiscal years end on the farm's year-end. Statements are accrual-based where available and otherwise adjusted from cash.
- Program payments and crop insurance proceeds are included in revenue when received. Supply-managed quota values are not included in land value.
- A year of crop failure is included in the five-year set; the Olympic average dampens it.
- Seasonal operating advances are tested separately against expected crop revenue, as set in *Agriculture Lending: Pricing and Risk Parameters*. Principal and interest on operating lines is not part of term debt service unless the line is term-out.
- Land class and appraisal date matter: appraisals older than three years are refreshed before sizing.

## Worked example

Illustrative values, not current parameters.

1. Net farm income for five years (CAD): 310,000, 285,000, 420,000, 240,000 and 345,000. Drop 420,000 and 240,000. Normalized net farm income = (310,000 + 285,000 + 345,000) ÷ 3 = 313,333.
2. Add non-farm income 22,000, depreciation 96,000 and term debt interest 74,000. Deduct family living 82,000 and income taxes 18,000. Cash available = 405,333.
3. Annual principal and interest on term debt and capital leases is 285,000, so coverage = 405,333 ÷ 285,000 = 1.42x.
4. Current assets 780,000 over current liabilities 520,000 give a current ratio of 1.50 and working capital of 260,000.
5. Stress: grain and oilseed revenue of 700,000 with an assumed 15% price decline (the larger of the two crop shocks) removes 105,000. Stressed cash available = 300,333 and stressed coverage = 1.05x.
6. Land: 640 acres of cropland appraised at 7,800 an acre is 4,992,000. At an assumed advance rate of 55%, the land-secured limit is 2,745,600.

## Parameters

The calibrated parameters are the minimum coverage and current ratio, the stressed coverage floor, the land advance rates by land class, the commodity price, yield and input shocks, the family living minimum and the averaging method. Current values are in the *Agricultural Borrowing Capacity: Parameter Schedule*, and headline limits are in *Agriculture Lending: Pricing and Risk Parameters*.

## Controls and governance

The Head of Agriculture and Agri-Food owns the method. Fathom's farm spreading template is reviewed annually, and the annual review re-performs the Olympic average and the stress. Weather deferrals and restructures follow *Agriculture Annual Review* (SOP) and the special loans process. The Chief Commercial Credit Officer approves parameter changes.

## Regulatory basis

Farm lending follows OSFI expectations for prudent credit risk management and the Bank Act's rules on security. Government programs such as AgriStability and crop insurance affect revenue and are described in federal and provincial program rules.

## Related documents

*Agriculture Lending: Staff Operating Guide*, *Seasonal Operating Credit Renewal and Crop Margin Review Procedure*, *Commercial Cash Flow and Debt Service Coverage*, *Agriculture Lending* (product sheet).
