---
title: "Hedge Accounting Effectiveness Testing"
id: hedge-effectiveness-testing
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Asset-Liability Management"
version: "2.3"
effective: 2026-01-12
review: 2027-01-12
summary: "How Juniper Bay tests the effectiveness of fair value and cash flow hedges using dollar offset and regression and measures ineffectiveness."
systems: [keystone-alm, anchor]
policies: [accounting-policy-manual]
refers_to: [hedge-effectiveness-testing-parameters, irrbb-policy-limits-schedule]
related: [accounting-policy-manual, irrbb-eve-and-nii, ifrs-compliance-mapping, treasury-asset-liability-management-procedure, finance-accounting-policy-procedure]
---

# Hedge Accounting Effectiveness Testing

## Purpose and scope

Corporate Treasury uses interest rate swaps to hedge fixed-rate assets and liabilities, floating-rate loans and the bank's net investment in foreign operations. Hedge accounting lets the gain or loss on the swap and the offsetting loss or gain on the hedged item reach profit or loss in the same period, but only for hedges that are documented at inception and shown to be effective. This methodology explains how Asset-Liability Management tests effectiveness, measures any ineffectiveness that must be recorded, and manages macro hedges of pools of mortgages and deposits. It applies to every designated hedge in Keystone and the resulting entries in Anchor. Internal designation thresholds and rebalancing triggers are in the *Hedge Accounting Effectiveness Testing: Parameter Schedule*. The accounting rules themselves are in the *Accounting Policy Manual*.

## Formula

Step 1. Designation. A hedge is a fair value hedge when it offsets changes in the fair value of a recognized asset or liability attributable to a hedged risk, and a cash flow hedge when it offsets variability in future cash flows. Documentation names the hedging instrument, the hedged item, the risk hedged, the hedge ratio and the test method.

Step 2. Dollar-offset ratio, on cumulative changes since designation:

```text
Dollar offset = - ( cumulative change in fair value of the hedging instrument ) / ( cumulative change in fair value of the hedged item or hypothetical derivative )
Effective if 80% <= Dollar offset <= 125%
```

Step 3. Regression, on periodic changes over at least eight observations:

```text
Change in hedging instrument = alpha + beta x change in hedged item + error
Effective if R-squared >= 0.80, beta between -1.25 and -0.80, and the F-test is significant
```

Step 4. Ineffectiveness to profit or loss:

```text
Fair value hedge:   Ineffectiveness = change in instrument + change in hedged item (the over- or under-hedge)
Cash flow hedge:    Effective portion to OCI = lesser of ( |cumulative change in instrument| , |cumulative change in hypothetical derivative| )
                    Ineffectiveness to profit or loss = the remainder
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Instrument change | Fair value change of the swap attributable to the hedged risk | CAD | Keystone |
| Item change | Fair value change of the hedged item for the hedged risk, or of a hypothetical derivative that perfectly hedges the risk | CAD | Keystone |
| R-squared, beta, alpha | Regression results | number | Keystone |
| Hedge ratio | Notional of instrument over notional of hedged item | decimal | Designation record |

## Conventions

- Effectiveness is assessed prospectively at designation and then at least every quarter, retrospectively and prospectively. The 80% to 125% corridor is the IAS 39 bright line. Under IFRS 9 the test is replaced by an economic relationship and a hedge ratio, and the same measurements serve as evidence.
- Fair values are on a clean basis, excluding accrued interest, and use the CORRA OIS curve for Canadian dollars and the SOFR curve for US dollars.
- A hedge that fails a test stops hedge accounting from the last date it passed, unless the cause is identified and fixed, and a new hedge is designated.
- Macro hedges designate a portfolio layer of mortgages or deposits, with the hedged balance slotted into repricing buckets. Prepayment and withdrawal behaviour from the behavioural models determines how much of each bucket is likely to remain, and the designated amount is kept below that amount.
- Rebalancing adjusts the hedge ratio without ending the relationship. Forecast cash flows in a cash flow hedge must remain highly probable.
- Amounts are shown in thousands of dollars, ratios as percentages to one decimal place, and regression statistics to three decimals.

## Worked example

Illustrative values, not current parameters. A pay-fixed, receive-floating swap hedges the interest rate risk of a CAD 100 million fixed-rate bond, in a fair value hedge. Over eight periods, the changes in fair value, in CAD thousands, are:

| Period | Hedged item | Swap | Period offset |
|---|---|---|---|
| 1 | −182 | +176 | 96.7% |
| 2 | −95 | +104 | 109.5% |
| 3 | −240 | +229 | 95.4% |
| 4 | −130 | +127 | 97.7% |
| 5 | −75 | +79 | 105.3% |
| 6 | −210 | +214 | 101.9% |
| 7 | −160 | +171 | 106.9% |
| 8 | −48 | +50 | 104.2% |

- Cumulative change in the item is −1,140 and in the swap +1,150. Dollar offset = 1,150 / 1,140 = 100.9%, inside the 80% to 125% corridor.
- Regression of the swap on the item gives a beta of −0.947 and an R-squared of 0.990, with a strongly significant F-test (F is about 568), so the regression test is also passed.
- Ineffectiveness = 1,150 − 1,140 = CAD 10 thousand, a gain recorded in profit or loss. The remaining movement offsets the hedged item's carrying value adjustment.

Cash flow hedge illustration: a swap that hedges floating-rate loan interest has a cumulative fair value gain of CAD 420 thousand and the hypothetical derivative has a cumulative change of CAD 400 thousand. The effective portion recorded in other comprehensive income is the lesser, CAD 400 thousand, and CAD 20 thousand is ineffectiveness in profit or loss.

## Parameters

The calibrated parameters are the internal dollar-offset band and regression threshold used as early warnings inside the 80% to 125% corridor, the number of consecutive breaches that triggers rebalancing or de-designation, the ineffectiveness amount that is reported to ALCO, and the maximum share of a macro hedge bucket that may be designated. Current values are in the *Hedge Accounting Effectiveness Testing: Parameter Schedule*. Authority to change a hedge designation is in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Asset-Liability Management owns the method. Hedge documentation is completed before the first trade date and approved by Accounting Policy. Keystone runs the tests each quarter, and Finance independently recalculates a sample and books the entries in Anchor. Changes to designations need the Chief Financial Officer's approval with Accounting Policy concurrence. Internal Audit and the external auditor review hedge files each year.

## Regulatory basis

Hedge accounting is governed by IAS 39 and IFRS 9, and disclosure by IFRS 7, not by OSFI. The designations are consistent with the bank's interest rate risk management under OSFI Guideline B-12.

## Related documents

*Accounting Policy Manual*, *Interest Rate Risk in the Banking Book: EVE and NII*, *IFRS Compliance Mapping*, *Asset-Liability Management: Operating Procedure*.
