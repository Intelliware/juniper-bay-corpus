---
title: "Business Account Analysis and Earnings Credit"
id: cash-management-account-analysis
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Cash Management Services"
version: "1.9"
effective: 2026-02-23
review: 2027-02-23
summary: "How the account analysis statement is built: average collected balance, reserve, earnings credit, service charges by activity and net fees."
systems: [portside, tidewater]
products: [cash-management]
refers_to: [cash-management-account-analysis-parameters, sop-account-analysis-billing]
related: [cash-management-operating-guide, cash-management-pricing-and-parameters, business-fee-guide, commercial-cash-management-services-procedure]
---

# Business Account Analysis and Earnings Credit

## Purpose and scope

This methodology describes how Cash Management Services turns a business client's balances and transaction activity into a monthly account analysis statement. Clients on analysis pricing offset service charges with an earnings credit on their balances, instead of paying list prices item by item. It applies to Portside clients with an analysis agreement. Relationship managers, client service teams and the billing team rely on it, and clients receive the statement through the portal.

## Formula

**Step 1. Average collected balance.**

```text
Average collected balance = Average ledger balance − Average uncollected funds (float)
```

Both averages are daily averages for the statement month, summed over the accounts in the analysis group.

**Step 2. Investable balance.**

```text
Investable balance = Average collected balance × (1 − Reserve percentage)
```

**Step 3. Earnings allowance.** Balances are credited tier by tier at the earnings credit rate (ECR) for each tier.

```text
Earnings allowance = Σ over tiers (Investable balance in tier × Tier ECR) × Days in month ÷ 365
```

**Step 4. Service charges.**

```text
Service charges = Σ over services (Volume × Unit price) + Monthly account and portal fees
```

**Step 5. Net fees.**

```text
Net fees = Service charges − Earnings allowance, floored at zero
```

If the allowance exceeds the charges, the difference is the excess earnings allowance, which is not paid out and does not carry forward unless the agreement says so.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Average ledger balance | Daily closing ledger balance, averaged | CAD | Tidewater |
| Uncollected funds | Items deposited but not yet available | CAD | Tidewater |
| Reserve percentage | Share of collected balances the bank keeps out of the credit | % | Parameter schedule |
| Tier ECR | Annual earnings credit rate for the tier | % | Parameter schedule |
| Volume | Count of items or events in the month | items | Portside |
| Unit price | Price per item or per month for the service | CAD | Parameter schedule, agreement |

## Conventions

- Days in the month are actual; the year is 365 days, including in a leap year.
- Tiers are marginal: the first part of the investable balance earns the first tier rate, the next part the second, and so on.
- The earnings credit rate is reviewed monthly against the bank's overnight rate and takes effect on the first day of the next statement month. It is never negative.
- Volumes count at the processing date; reversed items are removed from the count.
- Charges and credits are rounded to the cent, per line.
- Sales tax is added to the net fees where it applies, and is not credited by the allowance.
- Service prices in an agreement that differ from the standard analysis prices override the schedule for that client. Prices for non-analysis clients are in the *Business Banking Fee Guide*.

## Worked example

Illustrative values, not current parameters. A client's group has an average ledger balance of CAD 1,680,000 and average float of CAD 230,000 in a 31-day month.

1. Average collected balance = 1,680,000 − 230,000 = 1,450,000.
2. With an assumed 3.5% reserve, investable balance = 1,450,000 × 0.965 = 1,399,250.
3. Assumed tiers: 1.00% on the first 500,000 and 1.40% on the next 1,500,000. The first tier gives 5,000, the second 899,250 × 1.40% = 12,589.50, a total of 17,589.50 a year. For 31 days: 17,589.50 × 31 ÷ 365 = CAD 1,493.90 of allowance.
4. Charges: 1,300 deposited items at 0.30 = 390.00; 5,200 EFT items at 0.15 = 780.00; 310 cheques paid at 0.40 = 124.00; 310 positive pay items at 0.05 = 15.50; 120 lockbox items at 0.85 = 102.00; account maintenance 35.00; portal 60.00. Total 1,506.50.
5. Net fees = 1,506.50 − 1,493.90 = CAD 12.60 before sales tax.

## Parameters

The calibrated parameters are the earnings credit rate by tier, the reserve percentage and the unit prices for analysed services. Current values are in the *Business Account Analysis and Earnings Credit: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Cash Management Services owns the method. Portside calculates the statement; the billing team reconciles the allowance and fees to the general ledger each month under *Account Analysis Billing* (SOP). A sample of statements is re-performed each quarter. Any change to the earnings credit rate is approved before the month starts, and price changes require notice to clients under their agreements.

## Regulatory basis

The Bank Act's disclosure rules and good commercial practice require prices to be set out in the client agreement. Sales tax follows the Excise Tax Act and provincial rules. Balance reserve is an internal convention; Canadian banks are not subject to a statutory reserve requirement.

## Related documents

*Cash Management Services: Staff Operating Guide*, *Cash Management Services: Pricing and Risk Parameters*, *Business Banking Fee Guide*, *Portside Client Onboarding and Entitlements Set-Up Procedure*, *Account Analysis Billing* (SOP).
