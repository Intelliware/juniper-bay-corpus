---
title: "Asset-Based Lending Borrowing Base"
id: abl-borrowing-base
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Commercial Banking (mid-market)"
version: "1.8"
effective: 2026-02-09
review: 2027-02-09
summary: "How eligible receivables and inventory, advance rates, reserves and availability are calculated for asset-based lending facilities."
systems: [fathom, sextant]
products: [operating-line]
policies: [wholesale-credit-policy]
refers_to: [abl-borrowing-base-parameters, sop-abl-borrowing-base-monitoring]
related: [operating-line-operating-guide, commercial-commercial-banking-mid-market-procedure, commercial-debt-service-coverage, sextant-system-overview]
---

# Asset-Based Lending Borrowing Base

## Purpose and scope

This methodology explains how Juniper Bay turns a borrower's receivables and inventory into the amount it may lend at any time. It applies to asset-based lending facilities and to operating lines that are margined against current assets. The result is the borrowing base that the borrower certifies monthly and that the portfolio analyst checks. Relationship directors, collateral analysts in Sextant, and the Head of Commercial Banking (mid-market) rely on it to set availability.

## Formula

**Step 1. Eligible receivables.**

```text
Eligible receivables = Gross receivables
                       − Aged receivables (past the aging limit from invoice date)
                       − Cross-aged balances
                       − Contra accounts
                       − Affiliate and intercompany receivables
                       − Foreign receivables not insured or covered by a letter of credit
                       − Government receivables without a valid assignment
                       − Disputed, held-back and progress-billed amounts
                       − Concentration excess
```

**Cross-aging.** If the aged share of a single debtor's balance exceeds the cross-aging percentage, the whole remaining balance of that debtor is ineligible.

**Concentration excess.** For each debtor, the balance above the concentration cap (a percentage of total eligible receivables before the concentration test) is ineligible.

**Step 2. Eligible inventory.** Eligible inventory is finished goods and raw materials at cost, excluding work in progress, consigned, in transit, obsolete and slow-moving stock, and stock held by a third party without a landlord or bailee waiver.

**Step 3. Gross availability.**

```text
Receivable availability = Eligible receivables × receivable advance rate
Inventory availability  = lesser of (Eligible inventory × cost advance rate)
                          and (Net orderly liquidation value × NOLV advance rate)
Inventory availability is then limited to the inventory share of total availability.
Borrowing base = Receivable availability + Inventory availability − Reserves
```

**Step 4. Availability.**

```text
Availability        = lesser of (Facility limit, Borrowing base) − Loans − Letters of credit
Excess availability = Availability − Trade payables more than 60 days past due
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Gross receivables | Aged trial balance at the certificate date | CAD | Borrowing base certificate, Fathom |
| Net orderly liquidation value (NOLV) | Appraised recovery value of inventory | CAD | Sextant, third-party appraisal |
| Reserves | Priority payables and rent reserve | CAD | Fathom, collateral analyst |
| Loans, letters of credit | Utilization at the same date | CAD | Fathom |

## Priority payables and reserves

Canadian law ranks some claims ahead of the lender. The collateral analyst reserves unremitted source deductions (CPP, EI and income tax), GST/HST, unpaid wages up to the statutory amount of CAD 2,000 per employee, unpaid pension contributions and special payments, provincial employer health tax and realty taxes. A rent reserve covers landlord claims at leased premises without a waiver. Goods supplied in the 30 days before a bankruptcy may be repossessed by the supplier, so a reserve is set when the borrower buys from suppliers with that right.

## Conventions

- Aging runs from invoice date to the certificate date. Credits more than 90 days old are not netted against good balances.
- Amounts are in Canadian dollars. Foreign-currency receivables translate at the Bank of Canada daily rate on the certificate date.
- Percentages apply to amounts rounded to the dollar; availability rounds down to the nearest CAD 100.
- If the borrowing base is below outstandings, the facility is in an over-advance. The borrower must cure it by the date in the facility agreement.

## Worked example

Illustrative values, not current parameters.

1. Gross receivables CAD 6,850,000. Ineligible: aged 520,000; cross-aged 180,000 (a debtor with 410,000 owing, of which 230,000 is aged, so 56% aged exceeds an assumed 50% test, leaving 180,000 more); contra 95,000; affiliate 60,000; uninsured foreign 140,000; concentration excess 210,000. Total ineligible 1,205,000. Eligible receivables 5,645,000.
2. At an assumed 82% advance rate, receivable availability is 4,628,900.
3. Inventory at cost is 3,900,000. Excluded: work in progress 700,000, obsolete 250,000, third-party locations 180,000. Eligible inventory 2,770,000. The appraisal gives NOLV at 68% of cost, or 1,883,600. The lesser of 48% of cost (1,329,600) and 80% of NOLV (1,506,880) is 1,329,600.
4. Reserves: source deductions 118,000, GST/HST 64,000, wage claims 48 employees × 2,000 = 96,000, pension special payments 45,000 and three months of rent at 38,000 = 114,000. Total 437,000.
5. Borrowing base = 4,628,900 + 1,329,600 − 437,000 = 5,521,500.
6. Facility limit 7,500,000, loans 4,200,000 and letters of credit 350,000. Availability = 5,521,500 − 4,550,000 = 971,500. With 165,000 of trade payables past 60 days, excess availability is 806,500, or 10.8% of the limit.

## Parameters

The calibrated parameters are the advance rates by collateral type, the aging limit, the cross-aging percentage, the concentration cap, the insured foreign receivable advance rate, the rent reserve months and the field exam frequency. Current values are in the *Asset-Based Lending Borrowing Base: Parameter Schedule*, with the operating line values in *Operating Line of Credit: Pricing and Risk Parameters*. This document does not state them.

## Controls and governance

The collateral analyst re-performs the eligibility calculation on every certificate and reconciles the receivables ledger to the borrower's financial statements quarterly. Field examinations test aging, dilution and inventory counts. The Head of Commercial Banking (mid-market) owns the method; the Chief Commercial Credit Officer approves changes to the parameters. Exceptions and over-advances follow *ABL Borrowing Base Monitoring* (SOP).

## Regulatory basis

Priority claims reflect the Income Tax Act, Excise Tax Act, Canada Pension Plan and Employment Insurance Act deemed trusts, the Bankruptcy and Insolvency Act (including the 30-day goods repossession right and wage and pension priorities) and the Wage Earner Protection Program Act. Assignment of government receivables follows the Financial Administration Act. Credit risk treatment follows OSFI's capital rules.

## Related documents

*Operating Line of Credit: Staff Operating Guide*, *Annual Credit Review and Covenant Compliance Procedure*, *Commercial Cash Flow and Debt Service Coverage*, *ABL Borrowing Base Monitoring* (SOP).
