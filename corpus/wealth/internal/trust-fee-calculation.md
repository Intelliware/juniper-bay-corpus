---
title: "Estate and Trust Fee Calculation"
id: trust-fee-calculation
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Estates and Trusts (Juniper Bay Trust Company)"
version: "1.9"
effective: 2026-02-09
review: 2027-02-09
summary: "How Juniper Bay Trust Company calculates executor compensation on capital and revenue receipts and disbursements, the annual care and management fee, minimum fees and interim fees before the passing of accounts."
systems: [estatewise]
products: [estate-services]
refers_to: [trust-fee-calculation-parameters, estate-services-operating-guide, sop-estate-administration]
related: [estate-services-product-sheet, wealth-estates-and-trusts-juniper-bay-trust-company-procedure, private-banking-operating-guide, sop-estate-administration]
---

# Estate and Trust Fee Calculation

## Purpose and scope

This methodology explains how Juniper Bay Trust Company works out its fees when it acts as executor, trustee or attorney. It covers executor compensation, the annual care and management fee on assets held, minimum fees, time-based fees for exceptional work, interim fees and sales tax. It applies to every appointment administered in Estatewise. Trust officers, estate administrators and the billing team rely on it, and so do beneficiaries and courts, because executor compensation is subject to the rules of the court and the province or territory. The fee agreement signed at appointment, described in *Estate and Trust Services: Staff Operating Guide*, always governs.

## Formula

**Step 1. Executor compensation (a percentage-of-estate approach).**

```text
Capital receipts fee      = Rate on receipts × Capital receipts
Capital disbursements fee = Rate on disbursements × Capital disbursements
Revenue fee               = Rate on revenue × Revenue receipts
Executor compensation     = Capital receipts fee + Capital disbursements fee + Revenue fee
```

Capital receipts are the value of the assets collected and realized, at their value at date of death or sale. Capital disbursements are debts, taxes and legacies paid or distributed, excluding the fee itself. Revenue receipts are income earned by the estate during administration (interest, dividends and rent). Where the schedule sets a lower rate above a breakpoint, the lower rate applies to the part above it.

**Step 2. Care and management fee.** The fee is for holding and managing assets over time, and it is paid in addition to compensation for work already counted in the receipts and disbursements fees.

```text
Care and management fee = Average market value of assets under care × Annual rate × Days ÷ 365
```

**Step 3. Minimum fee.**

```text
Fee charged = greater of (Calculated fee, Minimum fee for the type of appointment)
```

**Step 4. Time-based fee.** Exceptional work, such as litigation support or the administration of an operating business, may be charged at the hourly rate of the person who did the work, where the fee agreement allows.

**Step 5. Interim fee.** Before the court has passed the accounts, the Trust Company may take fees on account up to a share of the estimated total.

```text
Interim fee limit = Estimated total compensation × Interim share
```

**Step 6. Sales tax.**

```text
Sales tax = Fees × Rate of HST or GST and provincial tax for the estate's province of residence
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Capital receipts, disbursements, revenue receipts | Estate accounting totals | CAD | Estatewise |
| Average market value | Mean of month-end values over the period | CAD | Estatewise |
| Rate, breakpoint, minimum, hourly rate | Fee schedule values | %, CAD | Parameter schedule |
| Days | Days assets were held under care in the period | days | Estatewise |

## Conventions

- Receipts and disbursements are accounted on the date they occur, in Canadian dollars. A foreign asset converts at the exchange rate on the day of receipt.
- Assets passing outside the estate (jointly held property, designated beneficiaries) are not receipts unless the executor administers them.
- Tax paid by the estate is a disbursement; the fee is not.
- Compensation is calculated per the schedule but remains subject to review: the court or beneficiaries may reduce it when the accounts are passed, and the Trust Company bears that risk on interim fees.
- Care and management fees are billed quarterly in arrears and prorated by days. A trust opened or closed mid-quarter is prorated.
- Fees and tax round to the cent. Amounts shown to the client are net of any fee waiver approved by the Head of Trust Products.

## Worked example

Illustrative values, not current parameters. An estate in Ontario administered by the Trust Company.

1. Capital receipts CAD 1,860,000, revenue receipts CAD 42,000 and capital disbursements CAD 1,650,000.
2. Assumed rates: 2.5% on capital receipts, 2.5% on capital disbursements and 5% on revenue. Compensation = 46,500 + 41,250 + 2,100 = CAD 89,850.
3. HST at 13% is CAD 11,680.50, so the total billed is CAD 101,530.50.
4. Before the passing of accounts an assumed interim share of 60% allows CAD 53,910 to be taken on account.
5. For a related trust, average assets are CAD 1,700,000 for 270 days. At an assumed care and management rate of 0.40% a year, the fee is 1,700,000 × 0.004 × 270 ÷ 365 = CAD 5,030.14.
6. A time-based charge of 12 hours for litigation support at an assumed CAD 300 an hour adds CAD 3,600 before tax.

## Parameters

The calibrated parameters are the compensation rates on capital receipts, capital disbursements and revenue, the breakpoint and lower rate for large estates, the care and management rate, the minimum fees, the hourly rates and the interim share. Current values are in the *Estate and Trust Fee Calculation: Parameter Schedule*. The published schedule that clients see is summarized in the *Estate and Trust Services* product sheet. This document states no calibrated values.

## Controls and governance

The Head of Estates and Trusts owns the method. Estatewise calculates fees; a second estate administrator reviews every compensation calculation before it is billed. Any variation from the schedule needs the written approval of the Head of Trust Products and is recorded in the fee agreement. The accounts are prepared for passing under *Estate Administration* (SOP). Fiduciary duties come before the Trust Company's commercial interests, so conflicts, for example where the group is a creditor of the estate, are managed under the Conflicts of Interest Policy.

## Regulatory basis

Executor compensation follows the provincial laws on trustees and estates (in Ontario, the Trustee Act and the courts' guidance on customary compensation), and the Trust and Loan Companies Act governs the Trust Company. Fees must be disclosed in writing before appointment. Sales tax follows the Excise Tax Act and provincial rules.

## Related documents

*Estate and Trust Services: Staff Operating Guide*, *Estate and Trust Services* (product sheet), *Estate Settlement: Executor File Opening and Asset Collection Procedure*, *Estate Administration* (SOP).
