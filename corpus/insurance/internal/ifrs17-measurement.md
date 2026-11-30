---
title: "IFRS 17 Insurance Contract Measurement"
id: ifrs17-measurement
division: insurance
classification: internal
doc_type: calculation-methodology
owner: "Head of Actuarial and Appointed Actuary"
version: "3.1"
effective: 2026-02-16
review: 2027-02-16
summary: "How Juniper Bay Insurance measures insurance contracts under IFRS 17: fulfilment cash flows, discounting, the risk adjustment, the contractual service margin and its release, the premium allocation approach, and onerous contract tests."
systems: [actuarial-engine, anchor]
policies: [accounting-policy-manual]
refers_to: [ifrs17-measurement-parameters, sop-ifrs17-quarter-end]
related: [ifrs-17-sustainment-and-automation-charter, insurance-actuarial-and-appointed-actuary-procedure, claims-reserving, sop-ifrs17-quarter-end, term-life-operating-guide]
---

# IFRS 17 Insurance Contract Measurement

## Purpose and scope

This methodology describes how Juniper Bay Insurance measures its insurance contracts under IFRS 17 (Insurance Contracts), the accounting standard that has applied to the group since the start of fiscal 2024. It covers the general measurement model, used for longer-duration products such as Term Life Insurance and Mortgage Protection Insurance, and the premium allocation approach, used for short-duration products such as Travel Medical Insurance and Card Balance Protection. The results flow to Anchor for the group's consolidation and to the Appointed Actuary, who reports on them. The Finance, Actuarial and Insurance leadership teams and the Audit Committee rely on them.

## Formula

**Step 1. Units of account.** Contracts are grouped by portfolio, then by annual cohort of issue, then by profitability: onerous, no significant possibility of becoming onerous, and remaining. Measurement is done for each group.

**Step 2. Fulfilment cash flows (FCF), general model.**

```text
FCF = Present value of future cash flows + Risk adjustment
Present value of future cash flows = PV(claims, expenses and other outflows) − PV(premiums and other inflows)
```

Cash flows are probability-weighted. Discount rates are current rates plus an illiquidity premium, matched to the liquidity of each portfolio.

**Step 3. Risk adjustment (RA).** The RA is the compensation the group requires for non-financial risk. It is measured at a confidence level.

```text
RA = Percentile z-score at the confidence level × Standard deviation of the present value of outflows (normal approximation)
```

Distributions that are not normal use a simulation to find the same percentile of the outcome.

**Step 4. Contractual service margin (CSM) at initial recognition.**

```text
CSM = maximum of (0, −FCF − pre-recognition cash flows)
If −FCF is negative (the group is onerous): CSM = 0 and the loss is booked at once as a loss component
```

**Step 5. CSM roll-forward.**

```text
Closing CSM = Opening CSM + CSM of new business + Interest accreted at the locked-in rate
              ± Changes in FCF relating to future service − CSM released
CSM released = CSM before release × Coverage units this period ÷ (Coverage units this period + Expected future coverage units)
```

The locked-in rate is the discount rate at initial recognition of the group.

**Step 6. Premium allocation approach (PAA).**

```text
Liability for remaining coverage (LRC) = Premiums received − Insurance acquisition cash flows deferred − Revenue recognized
Revenue recognized = Premiums for the period by passage of time (or by the expected pattern of risk)
Liability for incurred claims (LIC) = PV of claims incurred but not paid + RA
```

A group qualifies for the PAA if its coverage period is one year or less, or if the PAA gives a result that is not materially different from the general model. Claims expected to be paid within a year of occurrence are not discounted.

**Step 7. Onerous contract test.** Under the PAA, a group is tested for onerousness where facts indicate it may be.

```text
Onerous if Expected fulfilment cash flows for remaining coverage (including RA) > LRC carrying amount
Loss = Fulfilment cash flows − LRC carrying amount
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Cash flows | Expected premiums, claims, expenses, acquisition costs, by projection period | CAD | Soundings (actuarial engine), ClaimsDesk, Lifeline |
| Discount curve | Risk-free curve plus illiquidity premium | % | Corporate Treasury curve, parameter schedule |
| Confidence level | Percentile used for the RA | % | Parameter schedule |
| Coverage units | Measure of the service provided in each period | units | Parameter schedule, Lifeline |
| Locked-in rate | Discount rate at the date of initial recognition | % | Soundings |

## Conventions

- Projection runs to the end of the contract boundary, the point at which the group can reprice to reflect the risk or is no longer required to provide cover.
- Premiums are received at the start of each year in the examples below and claims are paid at the end of the year; actual models use monthly or quarterly steps.
- Interest accretion on the CSM uses the locked-in rate for the year; the effect of changes in discount rates on the LIC goes to the income statement or other comprehensive income as the accounting policy elects, as set in the *Accounting Policy Manual*.
- The RA and the discount curve are disclosed at the reporting date. The confidence level is a disclosure.
- Results are produced quarterly, by the sixth working day of the close. Rounding is to the dollar.
- Reinsurance contracts held are measured separately, using the same approach but with their own CSM.

## Worked example

Illustrative values, not current parameters.

1. A five-year term life group receives premiums of CAD 100,000 at the start of each year. Expected claims are 38,000, 40,000, 43,000, 47,000 and 52,000, and expenses are 6,000 a year, both at the end of each year. The assumed discount rate is 3.9%.
2. Present value of premiums = 463,847. Present value of outflows = 222,028.
3. The RA is assumed to be CAD 14,000. FCF = 222,028 + 14,000 − 463,847 = −227,819, so the group is profitable and the CSM at initial recognition is CAD 227,819.
4. In year 1, interest accretes at 3.9%: 227,819 × 0.039 = 8,885, giving 236,704 before release. Assumed coverage units are 500, 450, 400, 350 and 300, so year 1 provides 500 of 2,000, or 25%. CSM released = 236,704 × 25% = CAD 59,176. The closing CSM is CAD 177,528.
5. PAA: a one-year travel policy has a premium of CAD 480 and acquisition costs of CAD 60. LRC at the start is 420. After 5 months, revenue of 480 × 5 ÷ 12 = 200 is recognized and acquisition costs of 25 are expensed. LRC is 245.
6. Onerous test: expected claims of 335, expenses of 95 and an RA of 12 give fulfilment cash flows of 442 against an LRC of 420, so the group is onerous and a loss of 22 is recognized.

## Parameters

The calibrated parameters are the confidence level of the risk adjustment for the general model and for the liability for incurred claims, the illiquidity premium on the discount curve by portfolio, the coverage unit definitions by product and the combined ratio at which a PAA group is tested for onerousness. Current values are in the *IFRS 17 Insurance Contract Measurement: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Actuarial and Appointed Actuary owns the method. Model Risk Management validates the actuarial models under the Model Risk Management Policy. Finance reconciles the Soundings output to Anchor each quarter under *IFRS 17 Quarter End* (SOP), and the Audit Committee receives an annual report. Changes in methodology or parameters are approved by the Insurance Risk and Conduct Committee before use, and the *IFRS 17 Sustainment and Automation* programme is automating the quarterly run.

## Regulatory basis

IFRS 17 (Insurance Contracts), issued by the International Accounting Standards Board, applies. OSFI expects federally regulated insurers and their parent banks to apply it, and the Appointed Actuary follows the standards of practice of the Canadian Institute of Actuaries. Capital measures that depend on IFRS 17 balances are in *Insurance Subsidiary Capital Ratio*.

## Related documents

*IFRS 17 Sustainment and Automation: Programme Charter*, *Actuarial and Appointed Actuary: Quarterly IFRS 17 Close and Reserve Review Procedure*, *Claims Reserving and Incurred But Not Reported*, *IFRS 17 Quarter End* (SOP), *Term Life Insurance: Staff Operating Guide*.
