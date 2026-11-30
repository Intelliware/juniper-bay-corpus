---
title: "Claims Reserving and Incurred But Not Reported"
id: claims-reserving
division: insurance
classification: internal
doc_type: calculation-methodology
owner: "Head of Actuarial and Appointed Actuary"
version: "2.7"
effective: 2026-03-02
review: 2027-03-02
summary: "How Juniper Bay Insurance sets case reserves and estimates incurred but not reported claims with chain-ladder and Bornhuetter-Ferguson methods, development factors and a claims handling expense provision."
systems: [claimsdesk, actuarial-engine]
refers_to: [claims-reserving-parameters, sop-claims-adjudication]
related: [ifrs17-measurement, insurance-claims-procedure, insurance-actuarial-and-appointed-actuary-procedure, travel-medical-operating-guide, sop-travel-emergency-claims]
---

# Claims Reserving and Incurred But Not Reported

## Purpose and scope

This methodology explains how Juniper Bay Insurance estimates what it still has to pay on claims that have already happened. It covers case reserves set by claims adjudicators, the actuarial estimate of claims incurred but not yet reported (IBNR), development factors, the Bornhuetter-Ferguson method for recent periods and the provision for the cost of handling claims. It applies to Travel Medical Insurance, Health and Dental Insurance, Mortgage Protection Insurance, Loan and Line Protection, Card Balance Protection and Term Life Insurance. The Appointed Actuary signs off the reserves each quarter. Finance, Claims, Underwriting and the Insurance Risk and Conduct Committee rely on them.

## Formula

**Step 1. Case reserves.** An adjudicator in ClaimsDesk sets, for each open claim, an estimate of the amount still to be paid.

```text
Case reserve = Adjudicator's estimate of the total payment − Payments already made
```

**Step 2. The development triangle.** Arrange cumulative paid (or incurred) claims by accident period i (rows) and development age j (columns).

```text
Age-to-age factor f(j) = Σ over periods with both ages of C(i, j+1) ÷ Σ over the same periods of C(i, j)
Cumulative development factor CDF(j) = f(j) × f(j+1) × ... × f(last) × Tail factor
```

This is the volume-weighted factor. A tail factor covers development beyond the last observed age.

**Step 3. Chain-ladder ultimate.**

```text
Ultimate(i) = Latest cumulative claims(i) × CDF at the latest age
Unpaid claims(i) = Ultimate(i) − Paid(i)
IBNR(i) = Ultimate(i) − Reported incurred(i)   (reported incurred = paid + case reserves)
```

**Step 4. Bornhuetter-Ferguson (BF) for immature periods.** Where claims have developed too little for the chain-ladder to be reliable:

```text
Ultimate(i) = Latest cumulative claims(i) + Expected loss ratio × Earned premium(i) × (1 − 1 ÷ CDF at the latest age)
```

The expected loss ratio is an a priori estimate from pricing and recent experience. The term (1 − 1 ÷ CDF) is the share of the ultimate that has yet to emerge.

**Step 5. Claims handling expense provision.**

```text
Provision = Handling expense rate × Unpaid claims
```

**Step 6. Discounting and risk adjustment.** Under IFRS 17 the unpaid claims are discounted and a risk adjustment is added, as set out in *IFRS 17 Insurance Contract Measurement*; the undiscounted unpaid claims calculated here are the input.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| C(i, j) | Cumulative paid claims for accident period i at age j | CAD | ClaimsDesk |
| f(j) | Age-to-age development factor | ratio | Soundings (actuarial engine) |
| Tail factor | Development beyond the last observed age | ratio | Parameter schedule |
| Expected loss ratio | A priori ultimate claims ÷ earned premium | % | Parameter schedule |
| Earned premium | Premium earned in the accident period | CAD | Lifeline, Anchor |
| Handling expense rate | Cost to settle claims as a share of unpaid claims | % | Parameter schedule |

## Conventions

- Accident periods are quarters for short-tail lines (Travel Medical Insurance, Health and Dental Insurance) and years for long-tail lines (disability and creditor claims).
- The latest diagonal is projected at the valuation date, the quarter end. Claims reported late are included in the following period's data.
- Factors are selected by the actuary from the volume-weighted average, with judgement on outliers (for example a catastrophic travel claim), and the selection is documented.
- Large claims above the large-loss threshold in the reserving policy are removed and reserved individually.
- Amounts are in Canadian dollars; foreign-currency travel claims are converted at payment.
- Results are rounded to the nearest CAD 1,000 in reporting.
- Reinsurance recoveries are estimated separately and shown gross and net.

## Worked example

Illustrative values, not current parameters. A cumulative paid triangle in CAD thousands, five accident periods by five ages:

| Accident period | Age 1 | Age 2 | Age 3 | Age 4 | Age 5 |
|---|---|---|---|---|---|
| 1 | 1,000 | 1,800 | 2,200 | 2,400 | 2,460 |
| 2 | 1,100 | 1,950 | 2,380 | 2,590 | |
| 3 | 1,200 | 2,150 | 2,600 | | |
| 4 | 1,250 | 2,260 | | | |
| 5 | 1,400 | | | | |

1. Age-to-age factors: f1 = 8,160 ÷ 4,550 = 1.7934; f2 = 7,180 ÷ 5,900 = 1.2169; f3 = 4,990 ÷ 4,580 = 1.0895; f4 = 2,460 ÷ 2,400 = 1.0250.
2. With an assumed tail factor of 1.020, the cumulative factors are 1.0200 (age 5), 1.0455 (age 4), 1.1391 (age 3), 1.3862 (age 2) and 2.4861 (age 1).
3. Chain-ladder ultimates: period 1 = 2,460 × 1.0200 = 2,509; period 2 = 2,590 × 1.0455 = 2,708; period 3 = 2,600 × 1.1391 = 2,962; period 4 = 2,260 × 1.3862 = 3,133; period 5 = 1,400 × 2.4861 = 3,480.
4. Unpaid claims by period: 49, 118, 362, 873 and 2,080, a total of 3,482 (to rounding).
5. Period 5 has only 40.2% (1 ÷ 2.4861) of its ultimate paid, so the chain-ladder is volatile. With earned premium of 3,100 and an assumed expected loss ratio of 70%, the BF ultimate = 1,400 + 0.70 × 3,100 × (1 − 0.4022) = 2,697, against 3,480 from the chain-ladder. Unpaid claims for period 5 on the BF basis are 1,297.
6. Total unpaid with BF for period 5 = 49 + 118 + 362 + 873 + 1,297 = 2,699.
7. If case reserves outstanding on period 5 are 620, IBNR for that period = 1,297 − 620 = 677.
8. With an assumed handling expense rate of 4%, the provision is 0.04 × 2,699 = 108.

## Parameters

The calibrated parameters are the tail factor by line, the expected loss ratio by line, the handling expense rate, the maturity level at which the BF method replaces the chain-ladder, and the large-loss threshold. Current values are in the *Claims Reserving and Incurred But Not Reported: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Actuarial and Appointed Actuary owns the method. Reserves are calculated in Soundings from ClaimsDesk data, reviewed by a second actuary, reconciled to Anchor and approved by the Appointed Actuary each quarter. Back-testing compares prior estimates with actual development, and results go to the Insurance Risk and Conduct Committee. Case reserve practices in ClaimsDesk are audited by Claims quality assurance under *Claims Adjudication* (SOP). The models are validated under the Model Risk Management Policy.

## Regulatory basis

The Appointed Actuary signs the actuarial report in line with the Insurance Companies Act and the standards of practice of the Canadian Institute of Actuaries for claims liabilities. OSFI expects reserves that are adequate and supported by documented assumptions. IFRS 17 sets how the liability for incurred claims is discounted and adjusted for risk.

## Related documents

*IFRS 17 Insurance Contract Measurement*, *Claims: Creditor Disability Claim Adjudication Procedure*, *Actuarial and Appointed Actuary: Quarterly IFRS 17 Close and Reserve Review Procedure*, *Travel Medical Insurance: Staff Operating Guide*, *Travel Emergency Claims* (SOP).
