# Retail banking and cards: calculation methods (Canadian tier 1 practice)

Research to seed Juniper Bay Financial Group (JBFG, fictional, Toronto, FY ends Oct 31, "today" late 2026).
Regulatory statements are paraphrased. Real institutions appear only in Sources lists.
Research date: 2026-11-30. Items marked **[verify]** are listed in the final section.

Cross-cutting conventions used by Canadian banks (use these unless a section says otherwise):

- **Day count:** Actual/365 for consumer interest accrual (including leap years; the FCPF Regulations APR rules treat a day as 1/365 of a year). Some card and LOC systems use the daily periodic rate = annual rate / 365.
- **Rounding:** compute in full precision; round the posted amount to the cent, half-up. Rates disclosed to 2 decimals; APR may be rounded to the nearest 1/8 of a percentage point.
- **Business day:** excludes weekends and statutory holidays where the branch or deposit is held.
- **Payment application on loans:** accrued interest and charges first, then principal (FCPF Regulations APR rules assume this).

---

## 1. Fixed-rate mortgage payment (semi-annual compounding, not in advance)

**Formula**

- Effective periodic rate: `r = (1 + j2 / 2)^(2 / m) − 1`
- Payment: `PMT = P × r / (1 − (1 + r)^(−n))`
- Accelerated bi-weekly: `PMT_abw = PMT_monthly / 2` (paid 26 times a year)
- Accelerated weekly: `PMT_aw = PMT_monthly / 4` (paid 52 times a year)
- Equivalent effective annual rate: `EAR = (1 + j2 / 2)^2 − 1`

**Variables**

- `j2`: nominal annual rate compounded semi-annually (the contract rate, e.g. 4.79%)
- `m`: payments per year (12 monthly, 24 semi-monthly, 26 bi-weekly, 52 weekly)
- `n`: number of payments over the amortization (years × m), not the term
- `P`: principal including any capitalised default insurance premium
- `r`: rate per payment period

**Conventions**

- Compounding semi-annually, not in advance, is the Canadian norm for fixed-rate mortgages. Variable-rate mortgages are commonly compounded monthly (lender choice, must be disclosed).
- Interest on a regular payment schedule is calculated per period with `r`; interest adjustment for the stub period from funding to the first regular period start is per diem: `IAD = P × ((1 + r_daily)^days − 1)` or simple `P × j_eff × days / 365`.
- Round payment to the cent (some banks round up to the next cent so the final payment is smaller). Final payment adjusted for rounding residue.
- Accelerated frequencies shorten amortization because 26 half-payments equal 13 monthly payments a year.

**Worked example** (P = $500,000; j2 = 4.79%; 25-year amortization)

| Frequency | r (per period) | Payment |
|---|---|---|
| Monthly (n=300) | 0.3952406% | $2,848.54 |
| Bi-weekly (n=650) | 0.1822250% | $1,313.32 |
| Weekly (n=1300) | 0.0910710% | $656.36 |
| Accelerated bi-weekly | n/a | $1,424.27 |
| Accelerated weekly | n/a | $712.14 |

**Basis**

- *Interest Act* (federal), section 6: a blended-payment mortgage on real property must state the principal and the rate calculated yearly or half-yearly, not in advance; otherwise interest above 5% a year is not recoverable.
- *Interest Act* section 10: a borrower on a mortgage with a term over five years (individual, not a corporation) may prepay after five years with three months' interest.
- *Bank Act* Part XII.2 and the *Financial Consumer Protection Framework Regulations* (SOR/2021-181): pre-contract disclosure of APR, payment, prepayment charges; renewal statement at least 21 days before term maturity.

**Typical parameter ranges**

- 5-year fixed contract rates late 2026: roughly 3.9% to 5.0% (discounted); posted 5-year rates roughly 1.5 to 2.0 points above discounted rates.
- Terms 1 to 10 years (5 years dominant). Amortization 25 years insured (30 for first-time buyers and new builds), up to 30 years uninsured (some lenders 35).
- Prepayment privileges: 10% to 20% of original principal per year lump sum; 10% to 100% payment increase.

**Suggested JBFG SOPs**

- `MTG-CALC-001 Fixed-Rate Payment Calculation`: converts the semi-annual contract rate to the periodic rate and computes the payment for each frequency.
- `MTG-CALC-002 Interest Adjustment Date Calculation`: computes stub interest between funding and the first regular period.
- `MTG-OPS-010 Payment Frequency Change`: rules and recalculation when a client switches frequency mid-term.
- `MTG-DISC-003 Mortgage Cost of Borrowing Disclosure`: assembles the APR and cost of borrowing statement.

**Sources**

- https://laws-lois.justice.gc.ca/eng/acts/I-15/
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2021-181/FullText.html
- https://www.canada.ca/en/financial-consumer-agency/services/mortgages.html

---

## 2. Variable-rate mortgages: fixed-payment vs adjustable-payment, trigger rate and trigger point

**Formula**

- Adjustable-payment VRM (ARM): on each prime change, recompute `PMT = B × r / (1 − (1 + r)^(−n_rem))` using the new rate and remaining amortization.
- Fixed-payment VRM: payment fixed; the split changes: `Interest_t = B_(t−1) × r_t`; `Principal_t = PMT − Interest_t`.
- Contract rate: `rate = Prime + spread` (spread may be negative, e.g. Prime − 0.60%).
- **Trigger rate** (payment equals interest only), monthly compounding: `TR = PMT × 12 / B`. With semi-annual compounding: `TR = 2 × ((1 + PMT / B)^6 − 1)`. For other frequencies: `TR = PMT × m / B` (monthly-compounded equivalent).
- **Trigger point**: the balance at which the loan must be reset, typically `B ≥ TP% × original principal` (often 105%), or the balance exceeds the original loan or the maximum LTV (e.g. 80% of current appraised value for uninsured).
- Negative amortization when `rate > TR`: `B_t = B_(t−1) + (Interest_t − PMT)`.

**Variables**

- `B`: outstanding principal; `n_rem`: remaining amortization periods
- `Prime`: bank's prime lending rate (moves with the Bank of Canada policy rate; prime has been policy rate + 2.20% since 2015 era)
- `spread`: contractual discount or premium to prime fixed for the term
- `TP%`: trigger point percentage (contractual)

**Conventions**

- Interest accrues daily on the balance at the current rate; rate changes take effect the business day the prime change takes effect.
- Notice to client of rate change and of reaching trigger rate (FCPF requires disclosure of rate change information on variable-rate products; FCAC expects proactive outreach).
- At trigger point the bank requires one of: increased payment, lump sum, or conversion to fixed; at renewal the amortization must return to the original schedule.

**Worked example**: monthly payment $2,800, balance $480,000. Trigger rate (monthly compounding) = 2,800 × 12 / 480,000 = 7.00%. Semi-annual equivalent = 7.10%.

**Basis**

- FCPF Regulations: disclosure of how the variable rate is set, how payments change and what happens when rate changes exceed payment capacity.
- FCAC *Guideline on Existing Consumer Mortgage Loans in Exceptional Circumstances* (2023): expectations for relief, including temporary amortization extensions and waiving fees.
- OSFI public statements (2023-2024): concern about fixed-payment VRMs with negative amortization; capital treatment of negatively amortizing loans.
- Canadian Mortgage Charter (Finance Canada, 2023): expectations on relief and not charging interest on interest where amortization is extended.

**Typical parameter ranges**

- Spreads: Prime − 1.00% to Prime + 0.25% (late 2026; conditions vary).
- Trigger point: 100% to 110% of original principal; 105% is common.
- In 2022-2023 Bank of Canada estimated ~50% of fixed-payment VRM borrowers hit trigger rates.

**Suggested JBFG SOPs**

- `MTG-CALC-010 Prime Rate Change Processing`: reprices VRMs and ARMs on a prime change and recalculates ARM payments.
- `MTG-CALC-011 Trigger Rate and Trigger Point Monitoring`: daily calculation of each fixed-payment VRM's trigger rate and balance-versus-trigger-point test.
- `MTG-OPS-012 Negative Amortization Client Outreach`: notification and option menu when a mortgage crosses its trigger rate.

**Sources**

- https://www.bankofcanada.ca/2022/11/staff-analytical-notes-2022-19/
- https://www.canada.ca/en/financial-consumer-agency/corporate/transparency/briefing-packages-parliamentary-committee-appearances/standing-committee-finance-may-31-2024/variable-rate-mortgages-fixed-payments.html
- https://www.osfi-bsif.gc.ca/en/news/osfis-view-variable-rate-mortgages-fixed-payments-extended-amortizations
- https://www.canada.ca/en/financial-consumer-agency/services/mortgages/relief-options.html

---

## 3. Mortgage prepayment charges: three months' interest and IRD

**Formula**

- Three months' interest: `3MI = B_prepaid × c × 3 / 12` (some banks use the outstanding balance times the rate times 90/365)
- Interest rate differential: `IRD = B_prepaid × (c − comp) × t_rem` where `t_rem` = remaining months / 12. Some banks discount to present value: `IRD_PV = Σ (B_k × (c − comp) / m) × (1 + comp/m)^−k` over remaining periods.
- Comparison rate, **discounted method** (most big banks): `comp = Posted_rate(term closest to remaining term, today) − Discount_original`, where `Discount_original = Posted_rate(original term, at origination) − c`.
- Comparison rate, **contract/market method** (most monolines, credit unions): `comp = current_offered_rate(term closest to remaining term)`.
- Fixed-rate charge: `Charge = max(3MI, IRD)`. Variable-rate charge: `Charge = 3MI` (typically at current rate).
- Prepayment amount subject to charge: `B_prepaid = Amount_prepaid − unused annual prepayment privilege`.

**Variables**

- `c`: client's contract rate; `comp`: comparison rate; `B_prepaid`: amount being prepaid in excess of privileges
- `Posted_rate`: bank's published "posted" rate for a term (often 1.5-2.5 points above market rates)
- `t_rem`: remaining term in years (rounded per policy: exact days/365, or whole months)
- Remaining term matching: choose the posted term closest to the remaining term; when between terms, banks round down (e.g. 2.5 years left uses the 2-year rate) or interpolate. This choice must be disclosed.

**The posted-rate debate**: Using the posted rate minus the original discount produces a larger IRD than comparing contract rate to today's offered rate, because the discount can be large and posted rates for short terms are close to discounted rates. Court cases and FCAC decisions focused on whether the disclosure matched the method. FCAC's position: the method is the bank's choice but must be disclosed clearly, with the posted rate and discount shown.

**Worked example**: $300,000 prepaid, contract 5.49%, 30 months left, comparison 3.99%: IRD = 300,000 × 1.50% × 2.5 = $11,250; 3MI = 300,000 × 5.49% × 0.25 = $4,117.50. Charge = $11,250.

**Basis**

- FCPF Regulations: credit agreement must disclose any prepayment charge and how it is calculated, and the prepayment privileges.
- *Code of Conduct for Federally Regulated Financial Institutions: Mortgage Prepayment Information* (2012): annual statement information, a calculator on the website, explanation of how the comparison rate is set, and an estimate by phone.
- FCAC Commissioner's Guidance CG-9 (2013): disclose components including the posted rate and discount; simplified estimates must be flagged as estimates.
- *Interest Act* s.10: after five years on terms over five years, the charge is capped at three months' interest.
- Canadian Mortgage Charter: no prepayment charge where a client sells and moves within the mortgage term in certain hardship cases is an expectation, not law **[verify]**.

**Typical parameter ranges**

- Annual lump-sum privilege 10% to 20%; payment increase 10% to 100%.
- Posted-to-discount spreads at origination: 1.0 to 2.5 points.
- Admin/reinvestment fee on discharge: $200 to $400 plus provincial discharge fees.

**Suggested JBFG SOPs**

- `MTG-CALC-020 Prepayment Charge Calculation`: computes 3MI, IRD (discounted method), and applies privileges.
- `MTG-CALC-021 Comparison Rate Selection`: rule for picking the posted term matching the remaining term.
- `MTG-OPS-022 Prepayment Charge Quote and Waiver Authority`: quotes valid for N days and who may waive.
- `MTG-DISC-023 Annual Mortgage Statement Prepayment Content`: required content per the Code of Conduct.

**Sources**

- https://www.canada.ca/en/financial-consumer-agency/services/industry/laws-regulations/mortgage-prepayment-information-code.html
- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-guidance/guidance-9.html
- https://www.canada.ca/en/financial-consumer-agency/services/mortgages/reduce-prepayment-penalties.html
- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-decisions/decision-113.html

---

## 4. Mortgage qualification: GDS/TDS, MQR, insured vs uninsured, CMHC premiums, LTV, amortization, caps

**Formula**

- `GDS = (P&I_q + PropertyTax + Heat + 50% × CondoFees) / GrossMonthlyIncome`
- `TDS = (P&I_q + PropertyTax + Heat + 50% × CondoFees + OtherDebtPayments) / GrossMonthlyIncome`
- `P&I_q` = payment computed (section 1 formula) at the **qualifying rate** over the contract amortization: `Q = max(c + 2.00%, 5.25%)`
- `LTV = TotalSecuredLoans / min(PurchasePrice, AppraisedValue)`
- CMHC premium: `Premium = Loan × rate(LTV band) [+ 0.20% if amortization > 25 years]`; premium is added to the loan; provincial sales tax on premium (ON, QC, SK) is paid in cash.
- Minimum down payment (insured, price ≤ $1.5M): `5% × first $500,000 + 10% × (Price − 500,000)`.
- OSFI LTI test (portfolio): `LTI = AllLoansSecuredOnProperty / GrossAnnualIncome`; track share of new uninsured originations with `LTI > 4.5`.

**Variables and inclusions**

- Heat: actual or standard allowance (often $100 to $150 a month).
- Other debts: card payments at 3% of balance (CMHC), unsecured LOC at 3% of balance (or interest-only + amortised at MQR per lender policy), HELOC at qualifying payment, car loans/leases actual payments.
- Income: guaranteed salary; average of 2 years for variable/self-employed; rental income offset or add-back (50% to 100% depending on policy).

**Conventions and rules (status late 2026)**

- **MQR**: OSFI B-20 still prescribes for uninsured mortgages a qualifying rate of the greater of contract rate + 2% or 5.25%. In January 2026 OSFI said the LTI framework continues to operate alongside existing B-20 debt service expectations; it gave no change to the MQR. No later change was found. Insured mortgages use the same formula set by the Minister of Finance (since June 2021).
- **Straight switches**: since 21 November 2024, OSFI does not prescribe the MQR for an uninsured straight switch at renewal (same loan amount, no amortization increase; small costs allowed). Insured renewals switching lenders are also exempt (Finance, Nov 2024).
- **LTI limits**: in force since each lender's 2025 fiscal year start. Institution-specific limit on the share of new uninsured originations exceeding 4.5x LTI, reported quarterly. Loan includes all loans secured on the property (any lender, incl. HELOCs); excludes insured loans, reverse mortgages, renewals and pure amortization extensions.
- **Insured**: required where LTV > 80% at a federally regulated lender; purchase price must be < $1.5M (raised from $1M on 15 Dec 2024); max amortization 25 years, or 30 years for first-time buyers and buyers of new builds (since 15 Dec 2024; first-time buyers of new builds since 1 Aug 2024). CMHC GDS/TDS limits 39/44; minimum credit score 600 (one borrower).
- **Uninsured (conventional)**: LTV ≤ 80%; lender sets GDS/TDS limits, typically 39/44 (some 35/42 for weaker credit, higher for strong files).
- **HELOC**: revolving (non-amortizing) portion limited to 65% LTV; combined with amortizing mortgage up to 80% (OSFI B-20).
- **Portfolio insurance** and low-ratio insurability rules follow the insured criteria (including the $1.5M cap and amortization limits).

**CMHC homeowner premium schedule** (percentage of total loan, standard purchase)

| LTV | Premium |
|---|---|
| ≤ 65% | 0.60% |
| 65.01% to 75% | 1.70% |
| 75.01% to 80% | 2.40% |
| 80.01% to 85% | 2.80% |
| 85.01% to 90% | 3.10% |
| 90.01% to 95% | 4.00% |
| 90.01% to 95% non-traditional down payment | 4.50% |
| Amortization > 25 years | +0.20% |

**Basis**

- OSFI Guideline B-20 *Residential Mortgage Underwriting Practices and Procedures*: sound underwriting, MQR for uninsured loans, LTV limits, HELOC 65% cap.
- OSFI LTI limit framework (supervisory, published on OSFI site).
- *Insurance of mortgages*: *National Housing Act* and *Protection of Residential Mortgage or Hypothecary Insurance Act* with the *Eligible Mortgage Loan Regulations* (Finance Canada criteria: $1.5M cap, amortization, qualifying rate, 39/44 GDS/TDS for government-backed insurance).
- *Bank Act* s.418: a bank may not make a residential mortgage loan above 80% LTV unless it is insured.

**Typical parameter ranges**

- GDS 32% to 39%; TDS 40% to 44%. Credit score floor 600 to 680 for insured.
- Qualifying rate examples: contract 4.29% → Q = 6.29%; contract 3.09% → Q = 5.25%.
- Share of new uninsured loans above 4.5x LTI: industry fell from ~25% (boom) to low double digits in 2025-2026.

**Suggested JBFG SOPs**

- `MTG-UW-030 Debt Service Ratio Calculation (GDS/TDS)`: inputs, standard heat allowance, debt treatment, qualifying payment.
- `MTG-UW-031 Minimum Qualifying Rate Application`: computes Q and documents straight-switch exemptions.
- `MTG-UW-032 Default Insurance Eligibility and Premium`: eligibility (price cap, amortization, FTHB/new build) and premium calculation.
- `RISK-MTG-033 Loan-to-Income Portfolio Limit Monitoring`: quarterly LTI measurement and limit management for OSFI reporting.

**Sources**

- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/residential-mortgage-underwriting-practices-procedures-guideline-2017
- https://www.osfi-bsif.gc.ca/en/supervision/financial-institutions/banks/loan-income-limits-uninsured-mortgage-portfolios
- https://www.canadianmortgagetrends.com/2026/01/osfi-leaves-mortgage-stress-test-in-place-reaffirms-lti-limits-for-lenders/
- https://www.osfi-bsif.gc.ca/en/about-osfi/reports-publications/osfis-annual-risk-outlook-fiscal-year-2026-2027
- https://www.cmhc-schl.gc.ca/professionals/project-funding-and-mortgage-financing/mortgage-loan-insurance/mortgage-loan-insurance-homeownership-programs/premium-information-for-homeowner-and-small-rental-loans
- https://www.cmhc-schl.gc.ca/media-newsroom/notices/2024/cmhc-revises-homeowner-mortgage-loan-insurance-premiums
- https://www.canada.ca/en/department-finance/news/2024/12/boldest-mortgage-reforms-in-decades-come-into-force-today.html

---

## 5. HELOC: interest accrual and readvanceable limit

**Formula**

- Daily interest: `I_d = Balance_EOD × (Prime + spread) / 365`; monthly charge = Σ I_d over the statement period, charged on the statement date (simple interest, not compounded daily; unpaid interest is added to balance and then bears interest).
- Minimum payment: typically interest-only `= Σ I_d` (plus any fees).
- Readvanceable (combined) limit: `GlobalLimit = min(80% × AppraisedValue, approved global limit)`
- HELOC available limit: `HELOC_avail = min(GlobalLimit − Σ amortizing mortgage balances, 65% × AppraisedValue)` (revolving portion cannot exceed 65% LTV).
- As principal on the amortizing portion is repaid, `HELOC_avail` increases automatically ("readvance") up to the 65% cap.
- Qualification for HELOC (B-20): payment assumes the full authorised limit amortized over 25 years at the MQR.

**Variables**: `spread` (Prime + 0.50% to Prime + 1.00% typical; uninsured, secured), `AppraisedValue` (at origination; updated on refinance), sub-accounts (fixed or variable term segments).

**Conventions**: Actual/365; interest posted monthly; payment due ~21 to 25 days after statement; rate change effective on the prime change date. Credit limit increases need express consent (Bank Act s.627.32).

**Basis**: OSFI B-20 (65% cap on revolving, combined 80%, qualify on amortized basis; the 2023-2024 B-20 review raised expectations that the revolving portion be amortized when above 65% after paydowns, with readvanceable product guidance); FCPF Regulations (LOC information box, monthly statements).

**Typical parameter ranges**: Prime + 0.50% to + 1.00%; minimum limit $10k to $25k; annual fee $0 to $50 (often waived); appraisal $300 to $500.

**Suggested JBFG SOPs**

- `HELOC-CALC-040 Daily Interest Accrual and Monthly Posting`
- `HELOC-CALC-041 Readvanceable Limit Recalculation`: nightly recalculation of available limit with 65%/80% caps.
- `HELOC-UW-042 HELOC Qualification at Full Limit`: debt service on the full limit at MQR over 25 years.

**Sources**

- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/residential-mortgage-underwriting-practices-procedures-guideline-2017
- https://www.canada.ca/en/financial-consumer-agency/services/rights-responsibilities/rights-credit-loans/rights-lines-of-credit.html
- https://laws-lois.justice.gc.ca/eng/acts/B-1.01/section-627.32.html

---

## 6. Credit cards

**Formula**

- Daily periodic rate: `DPR = APR_type / 365` (366 in leap years at some issuers; disclose).
- Interest per transaction type: `Interest = Σ_days (DailyBalance_type × DPR_type)`, from the transaction (or posting) date to the payment date, when the grace period is lost.
- Grace period rule: if the statement balance is paid in full by the due date, no interest on new purchases shown on that statement. If not, interest is charged on each purchase from the transaction date (Canadian practice: retroactive to transaction date). Cash advances, balance transfers and convenience cheques accrue from the transaction date with no grace.
- Minimum payment (typical): `Min = max(floor $10, interest + fees + 1% × Balance)` or `max($10, 2% to 3% × Balance)`; plus any past-due amount and any over-limit amount. Quebec cardholders: at least 5% of the statement balance (fully phased in 1 Aug 2025).
- **Payment allocation (Bank Act)**: the minimum payment may be allocated as the bank chooses; any amount above the minimum must go first to the balance with the highest rate, then descending; or pro rata across balances by proportion.
- Repayment time disclosure: `n = −ln(1 − B × r / PMT) / ln(1 + r)` iterated with the minimum payment formula, assuming balance rounded up to the next $100, no new transactions, current rate.
- Cash advance fee: `max($3.50 to $5.00, 1% to 3.5% × amount)`.
- Over-limit: no over-limit fee where the limit is exceeded only due to a hold.

**Variables**: `APR_purchase` (19.99% to 22.99% standard; 12.99% low-rate; 29.99% to 30.99% some retail/store cards in 2025-2026 **[verify]**), `APR_cash` (21.99% to 24.99%), statement cycle (~30 days), due date (≥21 days after cycle end).

**Conventions**

- Interest is not compounded daily; it is charged on the statement date and then becomes part of the balance (so it compounds monthly).
- Statement must show: amount to pay to keep the grace period, estimated months/years to pay off with minimum payments, interest charged by type.
- Alerts: bank must send an electronic alert when available credit is below $100 (or a client-chosen amount).
- Credit limit increases: express consent each time; no "evergreen" consent.

**Basis**

- *Bank Act* Part XII.2 (in force 30 June 2022 under the Financial Consumer Protection Framework): minimum payment cannot be due less than 21 days after the cycle end; allocation of payments above the minimum to highest-rate balances first or pro rata; express consent for limit increases; no charges for exceeding the limit because of holds; low balance and available credit alerts.
- FCPF Regulations: information box content (rates, grace period days, minimum payment calculation, fees), statement content (s.66: repayment time estimate), APR formula (s.47).
- Quebec *Consumer Protection Act* (Bill 134, 2019): 5% minimum payment.
- *Criminal Code* s.347: criminal rate of interest lowered to 35% APR effective 1 Jan 2025.

**Typical parameter ranges**: grace period 21 to 25 days; annual fees $0 to $799; foreign transaction fee 2.5%; NSF on returned payment $25 to $45 (card returned payment fees are not subject to the deposit NSF cap **[verify]**); late payment can trigger penalty APR +5% after two missed payments in 12 months.

**Suggested JBFG SOPs**

- `CARD-CALC-050 Daily Interest and Grace Period Determination`
- `CARD-CALC-051 Minimum Payment Calculation (incl. Quebec 5% rule)`
- `CARD-CALC-052 Payment Allocation by Rate Tier`: Bank Act-compliant allocation of excess payment.
- `CARD-DISC-053 Statement Minimum-Payment Repayment Estimate`: algorithm for the months/years estimate.

**Sources**

- https://laws-lois.justice.gc.ca/eng/acts/B-1.01/page-68.html
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2021-181/FullText.html
- https://www.canada.ca/en/financial-consumer-agency/services/industry/bulletins/information-box-examples/credit-agreement-credit-card.html
- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-guidance/guidance-5.html
- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-decisions/decision-32714-321Q105.html
- https://www.opc.gouv.qc.ca/en/consumer/good-service/credit-collection-of-debts-and-personal-finances/credit-card/payment/minimum-payment

---

## 7. Deposits

**Formula**

- Savings daily accrual: `I_d = ClosingBalance_d × rate / 365`; paid monthly (posted on last business day or statement date).
- **Tiered (whole-balance) rate**: the entire balance earns the rate of the tier it falls in.
- **Blended (marginal) tiers**: `I_d = Σ_tiers (min(B, upper_k) − lower_k)^+ × rate_k / 365`.
- Bonus/promotional rate: `I_bonus = eligible new money × bonus rate × days / 365` for the promo window.
- GIC simple interest (annual pay): `I = P × r × days / 365`. Compound (paid at maturity): `M = P × (1 + r / k)^(k × t)` with k = 1 (annual) typical; partial years per day count.
- Redeemable GIC early redemption: interest recalculated at a reduced rate based on time held (e.g. 0% if < 30 or 90 days, then reduced rate schedule); or `Penalty = accrued interest forfeited`. Cashable GIC: full rate after 30 to 90 days.
- Non-redeemable GIC early redemption (exceptions only, e.g. death, hardship): `Proceeds = P + interest at reduced rate − reinvestment cost`.
- Overdraft interest: `I_d = OverdraftBalance_EOD × ODrate / 365`, charged monthly; plus monthly overdraft protection fee or per-use fee.
- NSF fee: maximum $10 per item, at most one per two business days for the same account, and none if the account is overdrawn by less than $10 (in force 12 March 2026).

**Conventions**: Actual/365; interest on closing ledger balance (some banks use the minimum daily balance for tier tests); rounding per day to 4 to 6 decimals, posting rounded to cents; GIC interest on 365-day basis even in leap years (disclose).

**CDIC coverage**: up to $100,000 (principal + interest) per depositor per category per member institution. Nine categories: deposits held in one name; joint; in trust for another; RRSPs; RRIFs; TFSAs; RESPs; RDSPs; FHSAs (since 1 April 2023); plus deposits held for paying realty taxes on mortgaged property. Eligible: savings and chequing, GICs and term deposits (no term limit since 2020), foreign-currency deposits (since 2020). Not eligible: mutual funds, stocks, bonds, crypto. **Pending**: the federal Budget 2026 (November 2026) proposes raising the limit to $250,000 and removing the limit on registered and tax-free account deposits; not yet law.

**Funds holds** (Access to Funds Regulations, personal accounts, Canadian-dollar cheques drawn on a Canadian institution):

| Cheque amount | In person with an employee | Other channels (ATM, mobile) |
|---|---|---|
| ≤ $1,500 | 4 business days | 5 business days |
| > $1,500 | 7 business days | 8 business days |

- First $100 available immediately in person (next business day otherwise). Exceptions: account open < 90 days, cheque endorsed more than once, older than 6 months, not CAD, or reasonable grounds to suspect fraud.
- Government cheques: cashed free with ID (up to $1,500 under the cashing rules).
- **Changed in 2026**: Budget 2025 Implementation Act, No. 1 (Royal Assent 26 March 2026) amends the Bank Act to raise immediate access to $150 and remove the in-person vs other-channel distinction; a March 2026 Finance release cites $250 and Bill C-15. Regulations to shorten hold days are being consulted on (2026). In-force date not confirmed.

**Basis**: *Bank Act* and *Access to Funds Regulations* (SOR/2012-24); *Cheque Holding Policy Disclosure (Banks) Regulations*; FCPF Regulations s.10.1 (NSF cap); *CDIC Act* and its Deposit Insurance Information By-law (disclosure); low-cost account commitment (≤ $4 a month, $0 for youth, students, GIS seniors, RDSP beneficiaries, from 1 Dec 2025).

**Typical parameter ranges**: savings 0.01% to 1.25% base, 2.5% to 3.5% promo; GIC 1-year 2.5% to 3.5%, 5-year 3.0% to 3.75% (late 2026); overdraft 19% to 22% plus $5 a month protection fee or $5 per use; foreign cheque hold up to 30 days.

**Suggested JBFG SOPs**

- `DEP-CALC-060 Daily Interest Accrual: Tiered and Blended Savings`
- `DEP-CALC-061 GIC Interest and Early Redemption Calculation`
- `DEP-OPS-062 Funds Hold Determination`: hold matrix, exceptions, immediate-access amount (update for 2026 amendments).
- `DEP-OPS-063 NSF and Overdraft Charge Application`: $10 cap, two-business-day rule, under-$10 de minimis.
- `DEP-DISC-064 CDIC Category Mapping and Disclosure`

**Sources**

- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2012-24/FullText.html
- https://www.canada.ca/en/financial-consumer-agency/services/banking/cashing-cheques.html
- https://www.canada.ca/en/department-finance/news/2026/03/minister-champagne-announces-new-10-cap-on-nsf-fees-and-other-measures-to-lower-banking-costs-for-canadians.html
- https://www.laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_3/page-32.html
- https://www.torys.com/our-latest-thinking/publications/2025/11/budget-2025-impact-on-financial-consumers
- https://www.cdic.ca/about-di/what-we-cover
- https://globalnews.ca/news/12138967/budget-2026-deposit-insurance/
- https://www.canada.ca/en/department-finance/programs/consultations/2025/deposit-insurance-review-paper.html

---

## 8. Personal loans and lines of credit

**Formula**

- Instalment loan payment: `PMT = P × r / (1 − (1 + r)^−n)` with `r = annual rate / m` (nominal compounded at payment frequency; monthly typical).
- Amortization row: `Int_k = B_(k−1) × r`; `Prin_k = PMT − Int_k`; `B_k = B_(k−1) − Prin_k`. Daily-accrual servicing: `Int_k = B × rate × days_in_period / 365`.
- Cost of borrowing: `C = Σ payments + other included charges − P` (included: interest, admin fees, required insurance, broker fees paid by the bank, required appraisal; excluded: optional insurance, prepayment charges, default charges, registry fees, mortgage default insurance, overdraft charges).
- **APR (FCPF Regulations s.47)**: `APR = C / (T × P_avg) × 100`, where `T` is term in years and `P_avg` is the average of principal outstanding at the end of each period before deducting that period's payment. May round to nearest 1/8%. Payments applied to costs first, then principal; month = 1/12, week = 1/52, day = 1/365.
- Unsecured LOC: daily interest as in section 5; minimum payment = interest or `max($50, 2% to 3% × balance)`.
- **Payment protection insurance (creditor insurance)**:
  - Loans, single premium: `Premium = Loan × rate(age band, term)`; monthly premium: `Premium = Balance or Payment × rate per $1,000`.
  - LOC/cards balance protection: `Premium_month = StatementBalance × rate` (e.g. $0.99 per $100) plus applicable provincial sales tax.

**Basis**: FCPF Regulations (APR, cost of borrowing, information box, prepayment rights: consumers may prepay non-mortgage loans without penalty, with pro rata refund of non-interest charges); *Bank Act* s.627.x (express consent, optional product disclosure); *Insurance Business (Banks and Bank Holding Companies) Regulations* (banks may sell only authorized creditor, travel and some other insurance in branches; cannot sell it from branch premises otherwise); *Criminal Code* s.347 (35% APR cap from 1 Jan 2025); provincial sales tax on premiums (ON 8%, QC 9%... **[verify]**). FCAC 2023-2024 review of creditor insurance sales practices.

**Typical parameter ranges**: unsecured loan Prime + 2% to Prime + 8% (or fixed 8% to 14%); terms 1 to 7 years (auto up to 8); unsecured LOC Prime + 2.5% to + 6%; student LOC Prime to Prime + 1%; creditor life rates $0.10 to $0.80 per $1,000 per month by age band.

**Suggested JBFG SOPs**

- `LEND-CALC-070 Instalment Loan Amortization Schedule`
- `LEND-CALC-071 APR and Cost of Borrowing Computation`: s.47 formula, inclusion/exclusion list, rounding.
- `LEND-CALC-072 Early Payoff and Rebate of Non-Interest Charges`
- `INS-CALC-073 Creditor Insurance Premium Calculation`: age bands, balance basis, sales tax.

**Sources**

- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2021-181/FullText.html
- https://www.canada.ca/en/financial-consumer-agency/services/banking/rights-new-protections/consumer-protection-framework.html
- https://laws-lois.justice.gc.ca/eng/acts/C-46/section-347.html

---

## 9. Retail credit scoring and adjudication

**Formula**

- Logistic scorecard: `log-odds(good) = β0 + Σ β_i × WoE_i`; points scaling: `Score = Offset + Factor × ln(odds)`, `Factor = PDO / ln(2)`, `Offset = TargetScore − Factor × ln(TargetOdds)`.
- Attribute points: `Points_ij = (β_i × WoE_ij + β0 / k) × Factor + Offset / k` (k = number of characteristics).
- Decision: approve if `Score ≥ Cutoff_approve`, refer if between, decline if below; plus policy rules (bankruptcy within 6 years, delinquency, fraud alert).
- Override rate: `Low-side override % = approvals below cutoff / applicants below cutoff`; `High-side override % = declines above cutoff / applicants above cutoff`.
- Unsecured TDS: `TDS = (all debt payments incl. new loan + housing cost) / gross monthly income`; revolving debt payment = 3% of limit or balance (policy choice).
- Credit card limit assignment: `Limit = min(cap by score band, income × multiplier (e.g. 10% to 30%), TDS headroom / 3%)`.
- PD calibration: `PD = 1 / (1 + odds)`; expected loss `EL = PD × LGD × EAD`.

**Conventions**: Bureau scores (Equifax/TransUnion Canada) 300 to 900; scorecards redeveloped every 3 to 5 years; monitoring via PSI (stability: < 0.10 stable, 0.10 to 0.25 watch, > 0.25 redevelop), Gini/KS for discrimination.

**Basis**: OSFI E-23 *Guideline on Model Risk Management* (revised, effective 1 May 2027 for all models incl. AI) **[verify date]**; OSFI B-20 for mortgage; OSFI Guideline B-10 not relevant; FCPF requirement to not provide credit without assessing ability, and Bank Act obligation to assess suitability/appropriateness (FCPF 2022: products must be appropriate for the consumer's circumstances); *Canadian Human Rights Act* (no prohibited grounds in models); provincial consumer reporting acts (consent and adverse action notice); PIPEDA.

**Typical parameter ranges**: PDO 20 points; target 600 points at 50:1 odds; approve cutoff bureau ~650 to 680 for prime cards; low-side overrides 2% to 5% (policy cap ~5%), high-side 5% to 10%; unsecured TDS max 40% to 45%; LOC income floor $15,000 to $60,000 for premium cards (e.g. $60k personal/$100k household for some Visa Infinite tiers).

**Suggested JBFG SOPs**

- `CRD-ADJ-080 Application Scorecard Decisioning and Cut-offs`
- `CRD-ADJ-081 Credit Override Governance and Reporting`: authority levels, monthly override-rate reporting.
- `CRD-ADJ-082 Unsecured Debt Service and Limit Assignment`
- `MRM-083 Scorecard Monitoring (PSI, Gini, Calibration)`

**Sources**

- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027
- https://www.canada.ca/en/financial-consumer-agency/services/banking/rights-new-protections/consumer-protection-framework.html
- Industry standard texts (Siddiqi, *Credit Risk Scorecards*, Wiley) for scaling conventions.

---

## 10. Branch and contact-centre operations metrics

**Formula**

- Service level: `SL = calls answered within T seconds / (calls offered − short abandons)` (target 80/30 or 80/20).
- Average speed of answer: `ASA = total queue time of answered calls / answered calls`.
- Abandon rate: `= abandoned after threshold / offered`.
- Average handle time: `AHT = (talk + hold + after-call work) / handled calls`.
- First contact resolution: `FCR = contacts resolved with no repeat within 7 days / total resolvable contacts` (repeat window 3 to 7 days or survey-based).
- Occupancy: `= handle time / logged-in available time`; Shrinkage: `= non-productive paid time / total paid time`.
- Staffing: Erlang C, `traffic A = calls per hour × AHT / 3600`; required agents for SL target, then `/ (1 − shrinkage)`.
- Branch wait time: `average time from ticket to service`; teller transactions per FTE hour.
- Cash recycler / vault limits: `cash on hand ≤ branch limit` (insured limit); excess shipped; minimum to meet forecast `= forecast withdrawals × days to next delivery × safety factor`.
- Teller balancing: `Variance = counted cash − system expected`; within tolerance → logged; above → investigation.

**Conventions**: intervals measured in 15 or 30 minutes; daily and monthly reporting; complaint handling time (FCPF: resolve within 56 days or provide final response; external complaints body ombudsman OBSI is the single designated ECB from 1 Nov 2024 **[verify]**).

**Basis**: no statutory formula. FCPF complaint-handling rules (Bank Act and *Complaints (Banks, Authorized Foreign Banks and External Complaints Bodies) Regulations*) set 56-day resolution. FCAC Guideline on complaint handling procedures (2023). Bank's internal cash insurance (bankers' blanket bond) drives cash limits.

**Typical parameter ranges**: SL 80% in 20 to 60 s; AHT 5 to 8 min (retail), 8 to 12 min (cards disputes); FCR 70% to 80%; abandon < 5%; occupancy 80% to 88%; shrinkage 30% to 35%; teller variance tolerance $5 to $20 per day (zero tolerance for ≥ $50 or repeat); branch cash limit $150k to $500k; recycler capacity 5,000 to 15,000 notes; teller drawer limit $10k to $30k.

**Suggested JBFG SOPs**

- `OPS-CC-090 Contact Centre Service Level and Staffing (Erlang)`
- `OPS-CC-091 Quality and FCR Measurement`
- `OPS-BR-092 Teller Balancing and Variance Investigation`
- `OPS-BR-093 Branch Cash and Recycler Limit Management`

**Sources**

- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-guidance/guideline-complaint-handling.html
- https://www.obsi.ca/

---

## Financial Consumer Protection Framework (FCPF) and FCAC

**What it is**: Bank Act Part XII.2 amendments plus the *Financial Consumer Protection Framework Regulations* (SOR/2021-181), in force **30 June 2022**, replacing older regulations such as the *Cost of Borrowing (Banks) Regulations* and *Credit Business Practices (Banks) Regulations*. Applies to banks, authorized foreign banks and federal credit unions.

**Obligations that affect calculations and disclosures**

- APR formula, cost of borrowing inclusions/exclusions, information boxes for credit agreements (mortgages, loans, LOCs, cards) and deposit accounts.
- 21-day minimum before a card minimum payment can be due; allocation of excess payments to the highest-rate balance; repayment-time estimate on statements.
- Express consent for any new product, charge or credit limit increase; no over-limit charges caused by holds; no overdraft charges without express consent.
- Electronic alerts: low balance in deposit accounts (below $100 or client-set), available credit below $100.
- NSF cap $10 (added in 2026).
- Mortgage renewal statement ≥ 21 days before term ends; notice of rate and fee changes (30 days for most fees).
- Appropriateness: products must suit the consumer's circumstances and financial needs.
- Complaint handling within 56 days; ombudsman (OBSI) referral.
- Low-cost and no-cost accounts (commitment, revised 1 December 2025).
- Whistleblowing and sales-practice policies; board oversight.

**FCAC role**: federal regulator supervising compliance with consumer provisions; issues guidelines and commissioner's guidance, conducts reviews, names institutions in violations and imposes administrative monetary penalties (up to $10M per violation for banks since 2022); financial literacy mandate. Open-banking oversight is moving from FCAC to the Bank of Canada (Budget 2025).

**Suggested JBFG SOPs**: `COMP-090 Disclosure Information Box Control`, `COMP-091 Express Consent Capture and Evidence`, `COMP-092 Fee Change Notification`, `COMP-093 Complaint Handling (56-day)`.

**Sources**

- https://www.canada.ca/en/financial-consumer-agency/services/banking/rights-new-protections/consumer-protection-framework.html
- https://www.canada.ca/en/financial-consumer-agency/news/2022/06/new-and-enhanced-protections-for-bank-customers-protections-take-effect-june-30-as-part-of-canadas-new-financial-consumer-protection-framework.html
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2021-181/FullText.html

---

## Uncertain or changed in 2025-2026

1. **OSFI MQR**: no change found up to Nov 2026. OSFI (Jan 2026) kept the MQR (greater of contract + 2% or 5.25%) and the LTI framework together, and opened a six-month consultation on a consolidated Credit Risk Management guideline (would subsume B-20). Outcome of that consultation (due ~summer/fall 2026) not found. The 5.25% floor is confirmed only by secondary sources for 2026.
2. **LTI limits**: institution-specific percentages are confidential; good material for JBFG's confidential parameter schedule (e.g. JBFG limit 18% of quarterly new uninsured volume above 4.5x).
3. **Cheque holds**: Bank Act amended March 2026 (immediate access $150; no channel distinction), with Finance citing $250 elsewhere; hold-day regulations under consultation. In-force date and final amounts not confirmed. FCAC page still shows $100 and 4/5/7/8 days.
4. **NSF cap $10**: in force 12 March 2026 per Finance; confirmed in SOR/2021-181 s.10.1.
5. **CDIC**: Budget 2026 (Nov 2026) proposes $250,000 per category and unlimited coverage for registered/tax-free deposits; not law. Current limit $100,000.
6. **CMHC premiums**: table is CMHC's current page (no effective date shown); +0.20% for > 25-year amortization confirmed. Whether Sagen/Canada Guaranty match exactly is assumed.
7. **Credit card store-card APRs and penalty APR**: ranges are market observation, not verified for 2026.
8. **OSFI E-23** effective date (1 May 2027) and its scope to retail scorecards: from memory, verify.
9. **OBSI as sole external complaints body** (from 1 Nov 2024) and the 56-day timeline: from memory, verify.
10. **Canadian Mortgage Charter** expectations on prepayment charges: paraphrased from memory, verify.
11. **Provincial sales tax rates on insurance premiums** (ON 8%, QC 9% vs 9.975%, SK 6%): verify per province.
12. **Card returned-payment fees** and whether they fall under the NSF cap (the cap applies to deposit accounts): verify.
13. Prime = Bank of Canada policy rate + 2.20%: conventional spread since 2015, not a rule.
