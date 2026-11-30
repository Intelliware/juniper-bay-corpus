---
title: "Trade Finance Fee and Exposure Calculation"
id: trade-finance-fees
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Trade Finance"
version: "1.4"
effective: 2026-02-02
review: 2027-02-02
summary: "How Trade Finance calculates letter of credit issuance and amendment fees, standby exposure with credit conversion, and documentary collection charges."
systems: [tradewind]
products: [letters-of-credit]
policies: [wholesale-credit-policy]
refers_to: [trade-finance-fees-parameters, letters-of-credit-pricing-and-parameters]
related: [letters-of-credit-operating-guide, sop-letter-of-credit-issuance, commercial-trade-finance-procedure, letters-of-credit-product-sheet]
---

# Trade Finance Fee and Exposure Calculation

## Purpose and scope

This methodology explains how Trade Finance charges for issuing and amending letters of credit and standby letters of credit, how it charges for documentary collections, and how it measures the credit exposure a guarantee creates. It applies to every instrument issued or handled in Tradewind. Trade finance officers, document examiners and relationship managers rely on the results; Credit uses the exposure measure against client limits.

## Formula

**Step 1. Issuance fee.** The fee is a percentage a year of the face amount, charged for the days the instrument is valid, with a minimum.

```text
Issuance fee = maximum of (Face amount × Annual rate × Days valid ÷ 365, Minimum fee)
```

Days valid run from the issue date to the expiry date. The annual rate and the minimum fee depend on the country risk band of the beneficiary's bank or the applicant's country, whichever is higher.

**Step 2. Amendment fee.**

```text
Amendment fee = Flat amendment fee
              + Extension fee  (Face amount × Annual rate × Added days ÷ 365)
              + Increase fee   (Increase in face × Annual rate × Remaining days ÷ 365)
```

The flat amendment fee is CAD 125 and is published in the *Letters of Credit and Guarantees* product sheet. The extension and increase fees are charged only where those changes occur, and the minimum fee does not apply to them.

**Step 3. Documentary collection.**

```text
Collection fee = maximum of (Face amount × Collection rate, Minimum) limited to Maximum, plus courier costs
```

**Step 4. Credit exposure.**

```text
Exposure = Face amount × Credit conversion factor, less cash margin held
```

Credit conversion factors follow the capital rules: 100% for a financial standby that substitutes for a loan, 50% for a performance standby or other transaction-related contingency, and 20% for a short-term, self-liquidating trade letter of credit. Exposure is the basis for client limit usage and the unsecured issuance authority in the letters of credit pricing and parameters document.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Face amount | Amount of the instrument | CAD or foreign currency | Tradewind |
| Days valid, Added days, Remaining days | Counted by calendar days | days | Tradewind |
| Annual rate | Rate for the instrument type and risk band | % a year | Parameter schedule |
| Minimum fee | Floor per issuance, by risk band | CAD | Parameter schedule |
| Credit conversion factor | Share of face counted as exposure | % | Capital rules |
| Country risk band | A to D grading of the country | A to D | Country risk team |

## Conventions

- Fees are charged in advance for the full validity period, with no refund if the instrument is cancelled early, unless the facility agreement states otherwise.
- Where an instrument has an evergreen clause, the fee is charged for each renewal period at the rate in force at renewal.
- Foreign-currency fees convert at the bank's selling rate on the charge date, then are rounded to the cent.
- Document examination charges (CAD 200 per presentation) are public and are separate from the issuance fee.
- Sales tax follows the applicant's province.
- Foreign-currency face amounts are converted at the daily rate to measure exposure.

## Worked example

Illustrative values, not current parameters. An import letter of credit of CAD 760,000 is valid for 270 days at an assumed 1.00% a year.

1. Issuance fee = 760,000 × 0.01 × 270 ÷ 365 = CAD 5,621.92 (above any assumed minimum).
2. The expiry is extended by 60 days: extension fee = 760,000 × 0.01 × 60 ÷ 365 = CAD 1,249.32. The amendment fee adds CAD 125.00.
3. The amount is also increased by CAD 250,000 with 200 days remaining: increase fee = 250,000 × 0.01 × 200 ÷ 365 = CAD 1,369.86.
4. Exposure: the instrument is a short-term trade letter of credit, so 20% × 760,000 = CAD 152,000. A CAD 2,000,000 performance standby counts 50%, or CAD 1,000,000.
5. A documentary collection of CAD 1,200,000 at an assumed 0.15% is CAD 1,800, before the minimum and maximum are applied.

## Parameters

The calibrated parameters are the issuance rate for import and standby instruments by country risk band, the minimum issuance fee by band, and the collection rate, minimum and maximum by band. Current values are in the *Trade Finance Fee and Exposure Calculation: Parameter Schedule*. Limits for unsecured issuance and cash margin are in *Letters of Credit and Guarantees: Pricing and Risk Parameters*.

## Controls and governance

The Head of Trade Finance owns the method. Tradewind calculates fees at issuance; an officer other than the maker reviews every manual fee override. Country risk bands are assigned by Risk Management and reviewed quarterly. Trade finance fee income is reconciled to the ledger monthly. Issuance follows *Letter of Credit Issuance* (SOP).

## Regulatory basis

Credit conversion factors come from OSFI's Capital Adequacy Requirements Guideline. Instruments follow international rules of practice for documentary credits, standbys and collections, issued by the International Chamber of Commerce. Sanctions screening follows the Enterprise AML/ATF and Sanctions Policy.

## Related documents

*Letters of Credit and Guarantees: Staff Operating Guide*, *Letter of Credit Issuance* (SOP), *Import Letter of Credit Issuance and Document Examination Procedure*, *Letters of Credit and Guarantees* (product sheet).
