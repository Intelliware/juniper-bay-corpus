# Research: calculation methods and procedures for a Canadian tier 1 bank

Scope: methods for the fictional Juniper Bay Financial Group (JBFG), Toronto. Its fiscal year ends Oct 31, and "today" is late 2026. The divisions covered are wealth, insurance, capital markets, payments, AML/ATF, commercial lending, finance and HR, plus SOP structure.

Each section has these parts: Formula(s), Variables, Conventions, Basis, Typical parameter ranges, Suggested Juniper Bay SOPs and Sources.

Notes:

- **Basis** paraphrases the law or regulator. It never quotes at length.
- **Parameter ranges** are typical industry values, meant for JBFG's confidential parameter schedules. They are not regulatory minimums unless marked **(reg)**.
- **Verified** means checked against a primary or near-primary source during this research (Nov 30, 2026). **From practice** means standard industry knowledge that should be treated as illustrative.

---

## 1. Wealth management

### 1.1 Registered plan contribution room

**Formulas**

- RRSP deduction limit (year Y) = min(18% × earned income in Y−1, RRSP dollar limit for Y) − pension adjustment (PA, Y−1) − past service PA + pension adjustment reversal (PAR) + unused RRSP room carried forward.
- TFSA room (Y) = TFSA annual limit (Y) + unused room carried forward + withdrawals made in Y−1. A withdrawal is re-credited on Jan 1 of the following year, not immediately.
- FHSA participation room (Y) = $8,000 + FHSA carryforward. The carryforward is capped at $8,000, so a client can contribute at most $16,000 in one year. The lifetime limit is $40,000.
- CESG (basic) = 20% × eligible contributions. The grant is capped at $500 per year of new room. With carried-forward grant room, the cap is $1,000 per year, earned by contributing $5,000. The lifetime CESG is $7,200 per beneficiary (basic plus additional).
- Additional CESG = 10% or 20% on the first $500 contributed per year. The rate depends on family net income, and this grant has no carryforward.
- RRIF minimum withdrawal = FMV at Jan 1 × factor(age at Jan 1).
  - Under age 71, factor = 1 / (90 − age).
  - From age 71 there are prescribed factors (post-2015 table): 71 = 5.28%, 72 = 5.40%, 73 = 5.53%, 74 = 5.67%, 75 = 5.82%, 76 = 5.98%, 77 = 6.17%, 78 = 6.36%, 79 = 6.58%, 80 = 6.82%, 81 = 7.08%, 82 = 7.38%, 83 = 7.71%, 84 = 8.08%, 85 = 8.51%, 86 = 8.99%, 87 = 9.55%, 88 = 10.21%, 89 = 10.99%, 90 = 11.92%, 91 = 13.06%, 92 = 14.49%, 93 = 16.34%, 94 = 18.79%, 95+ = 20.00%.
  - The annuitant may elect a younger spouse's age instead. The election must be made before the first payment.
  - No minimum applies in the year the RRIF is set up.

**Variables:** earned income (employment, net self-employment, net rental, taxable support received, and others), PA (reported on the T4 box 52), unused room, the annuitant's age at Jan 1, and FMV at Jan 1.

**Conventions**

- The RRSP deadline is 60 days after year-end, so for most years it falls on Mar 1 or Mar 2.
- An RRSP must mature by Dec 31 of the year the annuitant turns 71.
- Over-contribution tax:
  - RRSP: 1% per month on the excess above a $2,000 buffer.
  - TFSA: 1% per month on the highest excess in the month.
  - FHSA: 1% per month on the excess.
- FHSA carryforward room accrues only after the account is opened. The maximum participation period is 15 years, or until the end of the year the holder turns 71.
- Unused CESG room accrues until the end of the year the beneficiary turns 17. Contributions in the years the beneficiary turns 16 or 17 face extra eligibility conditions.

**Basis:** Income Tax Act s.146 (RRSP), s.146.3 (RRIF), s.146.2 and Part XI.01 (TFSA), s.146.6 (FHSA) and s.146.1 (RESP); Income Tax Regulations s.7308 (RRIF factors); Canada Education Savings Act (CESG, administered by ESDC); CRA's MP, DB, RRSP, DPSP, ALDA, TFSA limits page.

**Typical parameter ranges (verified)**

| Item | 2025 | 2026 | 2027 |
|---|---|---|---|
| RRSP dollar limit | $32,490 | **$33,810** | $35,390 |
| TFSA annual limit | $7,000 | **$7,000** | not yet published |
| YMPE | $71,300 | $74,600 | $76,700 |
| Money purchase (RPP DC) limit | $33,810 | $35,390 | $36,390 |
| DPSP limit | $16,905 | $17,695 | $18,195 |

- The cumulative TFSA room for someone eligible since 2009 is $109,000 in 2026.
- The FHSA has an $8,000 annual limit and a $40,000 lifetime limit. Neither is indexed.

**Worked example:** For 2026 RRSP room, earned income for 2025 is $160,000, so 18% is $28,800. That is below the $33,810 limit. Subtract the PA of $6,500 and add carryforward of $4,200. The 2026 RRSP deduction limit is $26,500.

### 1.2 Withholding tax on RRSP and RRIF withdrawals (verified)

**Formula:** withholding = lump-sum amount × rate for the band.

| Lump sum | Rate outside Quebec | Rate in Quebec |
|---|---|---|
| Up to $5,000 | 10% | 5% federal + 14% provincial |
| $5,000.01 to $15,000 | 20% | 10% federal + 14% provincial |
| Over $15,000 | 30% | 15% federal + 14% provincial |

**Conventions**

- Non-residents pay a flat 25% under Part XIII, which a tax treaty may reduce.
- RRIF minimum payments carry no withholding. Only the excess over the minimum attracts lump-sum withholding.
- CRA expects a series of withdrawals made close together to be combined when choosing the rate.
- Report on the T4RSP or T4RIF slip (in Quebec, also the RL-2).
- An HBP (Home Buyers' Plan, withdrawal limit $60,000 since Apr 2024) or LLP (Lifelong Learning Plan) withdrawal, made with a T1036 or RC96 form, has no withholding.

**Basis:** Income Tax Act s.153(1) and Income Tax Regulations s.103(4) (lump-sum rates); Quebec Taxation Act. The Quebec provincial rate was 15% before 2023 and has been 14% since.

### 1.3 Fee-based account billing

**Formulas**

- **Tiered (marginal) fee:** fee = Σ over tiers of (AUM in tier × tier rate). This works like income-tax brackets.
- **Blended (cliff) fee:** fee = total household AUM × the single rate for the bracket the total falls into.
- **Effective rate** = annual fee / average AUM.
- **Daily accrual:** daily fee_d = AUM_d (close) × annual effective rate / 365 (or 366 in a leap year).
- **Quarterly bill** = Σ daily fee_d over the quarter. Billed in arrears, it is booked in the first 5 to 10 business days after quarter-end.
- **Alternative (average-balance method):** fee = average daily AUM over the quarter × annual rate × days in quarter / 365.
- **HST and GST on fees:** an Ontario client pays 13% HST, and the rate follows the client's province.

**Conventions**

- Householding aggregates related accounts to set the tier, and the fee is allocated back pro rata.
- Exclusions are typical: cash above X%, in-house mutual funds that already carry a management fee (to avoid double charging), and unsupervised assets.
- Minimum annual fees are $1,000 to $5,000.
- Partial periods are prorated by days.
- The fee is debited from the account, or from a nominated non-registered account. Paying a registered account's fee from outside the plan is a tax structuring point: fees for RRSP and TFSA accounts must be paid from the plan, or advantage rules risk applying (CRA's 2017 position, later deferred). This is flagged as a governance item.

**Typical parameter ranges (from practice)**

| Household AUM | Annual fee |
|---|---|
| First $500k | 1.25% to 1.50% |
| Next $500k | 1.00% to 1.25% |
| $1M to $2M | 0.75% to 1.00% |
| $2M to $5M | 0.50% to 0.75% |
| Over $5M | 0.25% to 0.50% |

- Discretionary (managed) programs carry +0.25% to +0.50%.
- Fixed-income-only accounts have rates 25% to 40% lower.

**Worked example (tiered):** AUM is $1.8M. The fee is 500k × 1.40% + 500k × 1.15% + 800k × 0.90% = 7,000 + 5,750 + 7,200 = $19,950 a year, an effective rate of 1.108%. A blended schedule (1.8M × 0.90%) gives $16,200.

### 1.4 Management expense ratio (MER)

**Formulas**

- MER = (management fees + operating expenses + fund-level taxes such as GST/HST) / average net asset value over the period, expressed as an annualised percentage. Fees waived or absorbed by the manager are excluded, and the waiver is disclosed.
- TER (trading expense ratio) = commissions and other portfolio transaction costs / average NAV. TER is disclosed separately and is not part of the MER.
- Fund Facts and ETF Facts show "fund expenses" = MER + TER.

**Conventions:** average NAV uses daily or weekly NAVs. A fund-of-funds includes the proportional MER of its underlying funds.

**Basis:** NI 81-106 (Investment Fund Continuous Disclosure), the MRFP requirements; NI 81-101 and the Fund Facts; CRM2 (NI 31-103 s.14.17) requires an annual report of charges and compensation in dollars. **Total cost reporting** (amendments to NI 31-103 and NI 81-106) took effect Jan 1, 2026. The first full-year reports, sent in early 2027, must show fund expenses in dollars and as a percentage.

**Typical ranges (from practice)**

| Product | MER |
|---|---|
| Bank-brand index mutual funds | 0.25% to 0.70% |
| Actively managed balanced, F-series (fee-based) | 0.80% to 1.20% |
| Actively managed balanced, A-series (embedded trailer) | 1.80% to 2.30% |
| ETFs | 0.05% to 0.70% |
| Money market | 0.20% to 0.60% |

### 1.5 Investment performance: TWR vs MWR (Modified Dietz)

**Formulas**

- **Time-weighted return (TWR):** split the period at each external cash flow. Each sub-period return is r_i = (EMV_i − BMV_i − CF_i) / BMV_i, depending on the convention for start-of-day flows. Then TWR = Π(1 + r_i) − 1.
  - A daily-valued TWR is "true" TWR.
  - Linking monthly Modified Dietz returns gives an approximate TWR.
- **Modified Dietz (approximates MWR):**
  - R = (EMV − BMV − ΣCF_i) / (BMV + Σ w_i × CF_i)
  - w_i = (CD − D_i) / CD, where CD is the number of calendar days in the period and D_i is the day of flow i. Use the end-of-day convention, so a flow on day D_i counts from the next day.
- **True money-weighted return (IRR):** solve BMV × (1+R)^(T) + Σ CF_i × (1+R)^((T − t_i)) = EMV.
- **Annualise:** (1 + R_cumulative)^(365/days) − 1, applied only to periods longer than one year.

**Conventions**

- Calculate returns net of fees for client reporting.
- Calculate returns gross of fees for composite and manager evaluation.
- Accrued income is included in market value.
- Do not annualise periods under one year.

**Basis:** NI 31-103 s.14.19 (CRM2 annual investment performance report). It requires a **money-weighted** (dollar-weighted) annualised total percentage return, net of charges, for 1, 3, 5 and 10 years and since inception. The report must also show the change in market value and cumulative deposits and withdrawals. GIPS standards (voluntary) govern TWR composites.

**Worked example (Modified Dietz):** BMV is $500,000. A deposit of $50,000 arrives on day 11 of a 30-day month, so w = 19/30 = 0.6333. EMV is $562,000. R = (562,000 − 500,000 − 50,000) / (500,000 + 31,667) = 12,000 / 531,667 = 2.257%.

### 1.6 Suitability, KYC and risk profile (client focused reforms)

**Formula (typical bank-dealer methodology, from practice)**

- Risk tolerance score (RT) comes from a questionnaire of 6 to 10 weighted items, normalised to 0–100. The items cover willingness to accept loss, reaction to a 20% drawdown, and investment knowledge.
- Risk capacity score (RC) is scored separately from objective factors: time horizon, liquidity needs, income stability, net worth and the share of investable assets, and age and dependants.
- **Client risk profile = min(RT band, RC band).** The lower of the two governs, so capacity caps tolerance.
- Bands: Low, Low-Medium, Medium, Medium-High, High. These align with the standardised fund risk classification (CSA risk classification methodology: standard deviation bands of 0–6%, 6–11%, 11–16%, 16–20% and >20%, using a 10-year SD).
- **Portfolio-level suitability test:** the weighted average of holding risk ratings must be ≤ the client risk profile. The allowed concentration above the profile is a firm limit, for example a maximum of 10% to 20% of the portfolio in holdings rated one band above the profile. Larger concentrations need documented justification.

**Basis**

- The CSA client focused reforms amended NI 31-103 (ss.13.2, 13.2.01, 13.3, the 13.4 conflicts provisions and 13.18). The CIRO Investment Dealer and Partially Consolidated (IDPC) Rules 3200 series (KYC and suitability) and the Mutual Fund Dealer Rules mirror them. The suitability and KYC requirements took effect Dec 31, 2021. Firms must:
  - collect KYC including risk profile (both tolerance and capacity), time horizon, investment needs and objectives, financial circumstances, and personal circumstances
  - put the client's interest first in suitability determinations
  - consider the costs and reasonable alternatives available
  - meet product due-diligence (KYP) duties
- Trusted contact person and temporary hold provisions apply to vulnerable clients.

**Conventions**

- KYC must be refreshed at least every **12 months** for managed (discretionary) accounts and every **36 months** for other accounts **(reg)**, and promptly on any significant change.
- Suitability is reassessed on each trade or recommendation, account transfer in, KYC change, risk re-classification of a security, and change of representative.

**Ranges:** 5 risk bands; questionnaire scoring cut-offs at quintiles; a "capacity overrides tolerance" rule; an exception process for unsolicited trades with a signed acknowledgement.

### 1.7 Margin requirements (CIRO)

**Formula**

- Margin required on a long equity position = market value × margin rate.
- Loan value = MV × (1 − rate).
- Margin deficiency = Σ margin required − account equity (credit balance + MV of longs − MV of shorts). Within the house limits, a call is issued when equity drops below required margin.

**CIRO minimum rates for listed equities, long positions (from IIROC Dealer Member Rules carried into CIRO IDPC Rule 5300, verify the current text)**

| Security | Minimum margin |
|---|---|
| On the List of Securities Eligible for Reduced Margin (LSERM) | 30% (verified; dealer inventory 25%) |
| Price ≥ $2.00 | 50% |
| $1.75–$1.99 | 60% |
| $1.50–$1.74 | 80% |
| < $1.50 | 100% (no loan value) |

**Short positions:** at ≥ $2.00, 150% of MV (credit required). Lower-priced shorts carry higher or fixed per-share minimums.

**Conventions**

- House rates exceed the CIRO minimum (for example 50–100% on volatile or concentrated names).
- Concentration and "significant security position" rules reduce loan value.
- Margin is not permitted in RRSP, TFSA or FHSA accounts.
- CIRO refreshes the LSERM quarterly.
- Margin calls are due within 1 to 5 business days under house policy. Positions are liquidated after that.

**Basis:** CIRO IDPC Rules, Series 5000 (Dealer Member margin rules, Rule 5300 for equities). CIRO publishes the LSERM quarterly.

### 1.8 Trailing commissions and the DSC ban

**Formula:** trailer = average daily fund AUM held by the dealer × annual trailer rate / 365, paid monthly or quarterly by the fund manager to the dealer.

**Rates (from practice)**

| Fund type | Annual trailer |
|---|---|
| Equity, front-end or no-load A-series | 1.00% |
| Fixed income | 0.25% to 0.50% |
| Money market | 0.10% to 0.25% |
| F-series | 0% |

**Status (verified)**

- The CSA (National Instrument 81-105 amendments) banned deferred sales charge (DSC) purchase options effective **June 1, 2022**. Ontario harmonised to the same date.
- Existing DSC holdings run off their redemption schedules.
- On the same date, trailing commissions were banned for dealers that do not make a suitability determination, such as order-execution-only (OEO) or discount brokerages.
- Trailers remain permitted for full-service advice channels. Conflict-of-interest rules under the CFRs require them to be addressed in the client's best interest.

**Suggested Juniper Bay SOPs (Wealth)**

- **WM-SOP-014 Registered Plan Contribution and Over-contribution Monitoring:** validate contributions against room data and resolve over-contributions.
- **WM-SOP-022 RRIF Minimum Payment and Withholding Calculation:** set annual minimums at Jan 1, process elections and apply withholding bands.
- **WM-SOP-031 Fee-Based Account Billing and Fee Reversal:** run daily accrual and quarterly billing, and correct billing errors.
- **WM-SOP-040 KYC Refresh and Suitability Review:** handle 12- and 36-month refresh cycles, trigger events and the risk-profile mismatch workflow.
- **WM-SOP-055 Margin Call Issuance and Liquidation:** run the daily margin run, issue calls, escalate and liquidate.

**Sources**

- https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html
- https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/making-withdrawals/tax-rates-on-withdrawals.html
- https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/federal-government-budgets/budget-2015-strong-leadership/minimum-withdrawal-factors-registered-retirement-income-funds.html
- https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/first-home-savings-account/definitions.html
- https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-education-savings-plans-resps/canada-education-savings-programs-cesp/canada-education-savings-grant-cesg.html
- https://www.canada.ca/en/employment-social-development/services/student-financial-aid/education-savings/resp/resp-promoters/infocapsules/limits.html
- https://taxtips.ca/rrsp/withholding-tax-deducted-from-rrif-and-rrsp-withdrawals.htm
- https://www.ciro.ca/node/27256 (LSERM)
- https://www.ciro.ca/node/12133 (DSC ban)
- https://www.getsmarteraboutmoney.ca/learning-path/mutual-funds-segregated-funds/deferred-sales-charges-dsc-and-order-execution-only-oeo-trailer-bans-explained/
- https://mccarthy.ca/en/insights/blogs/canadian-securities-regulatory-monitor/csa-ban-certain-mutual-fund-trailing-commissions-takes-effect-june-1st-2022

---

## 2. Insurance (bank-owned creditor and life insurance)

### 2.1 Creditor insurance premium

**Formulas**

- **Mortgage life and critical illness (declining or outstanding balance basis):** monthly premium = (outstanding insured balance / 1,000) × rate per $1,000 × age-band factor × (1 + provincial premium tax, PST on insurance).
  - Rates are set by age at application and fixed for the term, or re-banded on renewal.
  - Joint coverage takes a joint discount of about 15% off the sum of the individual rates.
- **Line of credit and credit card (balance-based):** monthly premium = statement balance × monthly rate. An example is $0.99 per $100 of balance for a combined life, disability and job-loss package.
- **Disability and job loss on instalment loans:** premium = monthly payment × rate per $100 of payment. The benefit is the monthly payment, capped (for example at $3,000 per month), with a waiting period of 30 to 90 days.

**Pricing basis (insurer side)**

- Net premium = Σ_t [ v^t × t_p_x × q_{x+t} × expected balance_t ]
- Gross premium = net premium / (1 − expense loading − commission or distribution fee − profit margin)

**Conventions**

- The insurer is a subsidiary licensed under the Insurance Companies Act, or a third-party insurer.
- The bank acts as group policyholder and distributor.
- Bank Act restrictions limit which insurance can be promoted in branches: creditor, travel and other authorised types (Insurance Business (Banks and Bank Holding Companies) Regulations).
- Coverage is optional, and sales practices are reviewed by FCAC under the Financial Consumer Protection Framework.
- Provincial premium taxes are typically 2% to 4% of premium. Quebec, Ontario and Manitoba also levy retail sales tax on group and certain premiums: Ontario 8%, Quebec 9%, Manitoba 7%. Verify these rates.
- Insurers must follow CCIR/CISRO Fair Treatment of Customers guidance and the AMF's (Quebec) creditor insurance rules (the distribution-without-representative regime).

**Typical ranges (from practice)**

- Mortgage life: $0.10 to $0.60 per $1,000 per month at ages 18 to 50, up to about $1.20 or more at 60 to 69.
- Maximum entry age 65 to 69.
- Maximum insured amount $750k to $1M per life.

### 2.2 IFRS 17 basics

**Formulas**

- Fulfilment cash flows (FCF) = PV of future cash flows (probability-weighted, discounted at current rates) + risk adjustment (RA).
- Contractual service margin (CSM) at initial recognition = max(0, −(FCF + pre-recognition cash flows)). It represents unearned profit. A negative result is an onerous group, and the loss goes to P&L immediately.
- Subsequent CSM: CSM_close = CSM_open + new business CSM + interest accreted at the locked-in rate ± changes in FCF relating to future service − CSM release (from coverage units).
- CSM release in period = CSM before release × (coverage units provided this period / (units this period + units expected in future)).
- **Premium allocation approach (PAA):** liability for remaining coverage (LRC) = premiums received − insurance acquisition cash flows − revenue recognised. Revenue is recognised over the coverage period, typically by passage of time. The liability for incurred claims (LIC) = PV(claims) + RA.
- The PAA is eligible for coverage of 1 year or less, or where results are not materially different from the general model (GMM/BBA). Creditor balance-protection products on revolving credit are often on the PAA. Single-premium mortgage creditor with multi-year cover typically uses the GMM.
- Variable fee approach (VFA): for direct-participating contracts such as segregated funds.

**Risk adjustment conventions:** confidence-level technique (for example the 75th to 85th percentile), cost-of-capital method (6% CoC), or margins on assumptions. The confidence level is disclosed.

**Basis:** IFRS 17 Insurance Contracts, effective for annual periods beginning on or after Jan 1, 2023. OSFI expects federally regulated insurers to apply it. For a bank with an Oct 31 year-end, adoption came in fiscal 2024, starting Nov 1, 2023. Unit of account: portfolio → annual cohort → profitability group (onerous / no significant risk of becoming onerous / remaining).

### 2.3 LICAT ratio (brief)

**Formulas**

- Total ratio = (available capital + surplus allowance + eligible deposits) / base solvency buffer.
- Core ratio = (Tier 1 capital + 70% of surplus allowance + 70% of eligible deposits) / base solvency buffer.
- Base solvency buffer = Σ (credit + market + insurance + segregated fund guarantee risk requirements − credits for diversification, risk-sharing and qualifying reinsurance) × 1.05 scalar.

**Parameters**

- OSFI supervisory target: total ratio 100%, core ratio 70%.
- Minimum: total ratio 90%, core ratio 55%.
- Internal target ratios are typically 110% to 130%.

**Basis:** OSFI LICAT Guideline (updated for IFRS 17 in 2023, with annual revisions; LICAT 2025 and 2026 versions).

### 2.4 Claims reserving: chain ladder (brief)

**Formulas**

- Arrange cumulative paid or incurred claims C_{i,j} by accident period i and development period j.
- Age-to-age factor f_j = Σ_i C_{i,j+1} / Σ_i C_{i,j}, summed over rows with both values. This is the volume-weighted factor.
- Cumulative development factor CDF_j = Π_{k≥j} f_k × tail factor.
- Ultimate_i = C_{i, latest} × CDF_{latest}.
- IBNR_i = ultimate_i − reported_i, and reserve = ultimate − paid.
- Bornhuetter-Ferguson is used for immature years: ultimate = reported + expected loss ratio × premium × (1 − 1/CDF).

**Conventions:** discount under IFRS 17 for the LIC, and add the RA. The Appointed Actuary signs off, following CIA Standards of Practice.

**Suggested Juniper Bay SOPs (Insurance)**

- **INS-SOP-008 Creditor Insurance Enrolment, Premium Calculation and Cancellation Refund:** enrol, calculate premiums, refund unearned premium pro rata.
- **INS-SOP-017 Creditor Claim Adjudication:** intake, medical and job-loss evidence, decision timelines and appeal.
- **INS-SOP-025 IFRS 17 Quarterly Measurement and CSM Roll-forward:** run the actuarial models, reconcile, and post journals.
- **INS-SOP-033 LICAT Return Preparation and Capital Monitoring:** prepare the quarterly LICAT, check against target ratios and escalate.

**Sources**

- https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/life-insurance-capital-adequacy-test-2025-chapter-1-overview-general-requirements (LICAT)
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-92-330/ (Insurance Business (Banks and Bank Holding Companies) Regulations)
- https://www.canada.ca/en/financial-consumer-agency.html (FCAC)

---

## 3. Capital markets

### 3.1 Bond pricing and accrued interest (Canadian conventions)

**Formulas**

- Dirty price P = Σ_{k=1..N} [ (C/f) / (1 + y/f)^(k−1+w) ] + 100 / (1 + y/f)^(N−1+w)
  - w = days from settlement to the next coupon / days in the coupon period (the fraction of the period until the next coupon).
- Clean price = dirty price − accrued interest (AI).
- **Government of Canada AI convention:** AI = coupon rate × 100 × days since last coupon / 365 (Actual/365).
  - Because a half-year is not exactly 182.5 days, accrual over the period is capped at a half coupon. A long half-year (183 or 184 days) caps at C/2. That is the "182.5-day" nuance.
  - In ex-coupon or special situations, the Department of Finance technical guide prescribes the price and AI formula.
- **Short-dated bonds (final coupon period):** the price is computed with simple (money-market) yield. P_dirty = (100 + C/f) / (1 + y × d/365).
- **Treasury bills:** price = 100 / (1 + y × d/365), with an Actual/365 money-market yield.

**Variables:** C (annual coupon %), f (2 for GoC and most Canadian corporates, semi-annual), y (yield), N (remaining coupons), d (days).

**Conventions**

- Canadian bonds and equities moved to **T+1 settlement on May 27, 2024** (aligned with the US move).
- Money-market instruments typically settle T+0 or T+1.
- Corporate and provincial bonds use the same Act/365 semi-annual convention.
- Business day calendar: Toronto, plus Montreal for some issues.

**Basis:** Department of Finance Canada, Securities Technical Guide ("Determining bond and treasury bill prices and yields"); the Bank of Canada clean price calculator; the IIAC bond trading conventions.

### 3.2 Yield to maturity, duration and DV01

**Formulas**

- YTM: solve the price formula for y by iteration (Newton-Raphson).
- Macaulay duration D_mac = Σ t_k × PV(CF_k) / P, in years.
- Modified duration D_mod = D_mac / (1 + y/f).
- DV01 (PV01) = D_mod × P_dirty × 0.0001 × notional / 100. This is the dollar change for a 1 bp yield change.
  - Alternatively, use the bump-and-reprice central difference: DV01 = (P(y−1bp) − P(y+1bp)) / 2.
- Convexity = (1/P) × ∂²P/∂y².
- ΔP ≈ −D_mod × P × Δy + ½ × convexity × P × Δy².

**Worked example:** CAD 10,000,000 face, 5-year GoC bond, 3.00% coupon, priced at par, D_mod ≈ 4.59. DV01 ≈ 4.59 × 100 × 0.0001 × 100,000 = CAD 4,590 per bp.

**Ranges (DV01 limits, from practice):** desk DV01 limits run from CAD 50k to 2M per bp, depending on the desk. Key-rate DV01 buckets: 3M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y, 30Y.

### 3.3 FX forward points (covered interest parity)

**Formulas**

- F = S × (1 + r_quote × d / B_quote) / (1 + r_base × d / B_base).
  - For USD/CAD (base USD, quote CAD): F = S × (1 + r_CAD × d/365) / (1 + r_USD × d/360).
- Forward points = (F − S) × 10,000, in pips. A positive number is a premium, and a negative number is a discount.
- Customer all-in forward rate = mid forward ± customer spread (pips).

**Conventions**

- CAD money-market rates are Act/365 and USD rates are Act/360.
- **USD/CAD spot settles T+1**, unlike most pairs at T+2.
- Forward dates run from the spot date, with modified-following business day adjustment and the end-of-month rule.
- Cross-currency basis adjusts strict CIP in practice. Price from the market FX swap points rather than the theoretical rate.

**Worked example:** S = 1.3800. r_CAD = 2.50% (Act/365) and r_USD = 3.75% (Act/360), d = 91. F = 1.3800 × (1 + 0.025 × 91/365) / (1 + 0.0375 × 91/360) = 1.3800 × 1.006233 / 1.009479 = 1.37556. Points = −44.4.

**Ranges (customer spread, from practice)**

| Client | Spread |
|---|---|
| Large corporate | 2 to 10 pips |
| Mid-market commercial | 15 to 50 pips |
| Small business | 50 to 150 pips |

Retail is covered in §4.

### 3.4 CORRA compounding in arrears

**Formulas**

- Compounded CORRA for an interest period = [ Π_{i=1..n} (1 + CORRA_{i−L} × n_i / 365) − 1 ] × 365 / d.
  - n_i = calendar days that rate i applies (3 over a weekend), d = days in the interest period, L = lookback in business days.
- Index method (CORRA Compounded Index, published by the Bank of Canada, rebased to 100): rate = (Index_end / Index_start − 1) × 365 / d.
- Loans: interest = principal × (compounded CORRA + credit adjustment spread, if a legacy conversion + margin) × d / 365.

**Conventions**

- **Loans:** CARR-recommended terms are a 2-business-day lookback with observation shift and no lockout, or use **Term CORRA** (1M and 3M, forward-looking, published by a licensed administrator; usage is restricted to loans and related hedges).
- **OIS and swaps:** Act/365 fixed. Annual payment frequency for swaps over 1 year, and a single payment for 1 year or less. A 2-business-day payment delay.
- **CDOR** was **permanently discontinued after June 28, 2024**. Bankers' acceptances ended with it.
- Legacy derivatives fell back to compounded CORRA plus the ISDA fixed spread adjustment, which is the 5-year median CDOR − CORRA difference. ISDA tenor spreads: 1M 29.547 bp, 3M 32.138 bp (verify).

**Basis:** Bank of Canada (CORRA administrator since 2020); CARR recommendations and best-practice papers; ISDA 2006 Definitions and 2021 Definitions fallbacks.

### 3.5 Swap valuation

**Formulas**

- PV_fixed = Σ K × α_k × N × DF(t_k)
- PV_float = Σ F_k × α_k × N × DF(t_k). Forward compounded CORRA F_k comes from the projection curve. With single-curve OIS, PV_float ≈ N × (DF(t_0) − DF(t_n)).
- Receiver swap value = PV_fixed − PV_float.
- Par swap rate K* = PV_float / (N × Σ α_k × DF(t_k)).
- Discounting: CORRA OIS curve for collateralised CAD (CSA collateral in CAD). Cross-currency swaps need basis curves.

**Valuation adjustments (XVA):** CVA = Σ (EE_t × PD(t−1,t) × LGD × DF_t); also DVA, FVA, KVA and MVA as policy dictates.

### 3.6 Mark-to-market and independent price verification (IPV)

**Process**

- The front office marks daily.
- Product control (Finance) runs IPV at least monthly, and daily for liquid books. It compares desk marks with independent sources: dealer quotes, consensus services, exchange settlement and observed trades.

**Formulas**

- Variance = (desk mark − IPV price) × position sensitivity, for example DV01 × bp difference.
- Breach if |variance| > tolerance.
- Valuation adjustments: bid-offer (close-out to the exit price), model reserves, concentration and liquidity, day-1 P&L deferral for Level 3 positions.

**Conventions:** IFRS 13 fair value hierarchy, Levels 1, 2 and 3. Prudent valuation for capital follows OSFI CAR Chapter 9 (market risk and FRTB, Canadian implementation 2024). The Valuation Committee approves adjustments monthly. Material Level 3 moves are escalated.

**Tolerances (from practice)**

| Instrument | Tolerance |
|---|---|
| GoC bonds | 0.5 to 1 bp yield or 2 to 5 cents price |
| Provincials and corporates (IG) | 3 to 10 bp |
| High yield | 25 to 50 bp |
| FX spot and forwards | 1 to 5 pips |
| Swaptions vol | 0.5 to 1 vol |

Escalation applies above CAD 250k aggregate variance per desk.

### 3.7 Best execution and trade allocation

**Best execution**

- Dealers must make reasonable efforts to get the best execution reasonably available for a client order. The factors are price, speed, certainty of execution and overall cost.
- Policies are reviewed at least annually.
- Fixed income has fair-pricing obligations: a mark-up must be reasonable and the price must be fair relative to the market.
- Basis: CIRO IDPC Rules (best execution, Rule 3100 series), the Universal Market Integrity Rules (UMIR, equities, including order protection under NI 23-101), and NI 23-101 Trading Rules.
- **Metrics:** implementation shortfall = (execution price − arrival price) × quantity × side; also slippage vs VWAP, fill rate and venue analysis.

**Trade allocation**

- Block orders for multiple accounts need pre-trade allocation instructions. Partial fills are allocated pro rata to the pre-allocation at the average price.
- De minimis rounding rules apply.
- No post-trade cherry-picking. Allocation must be completed by end of day (house policy, within T+0).
- Exceptions need Compliance approval.

**Suggested Juniper Bay SOPs (Capital markets)**

- **CM-SOP-011 Daily Bond Pricing and Accrued Interest Validation:** check that clean, dirty and AI calculations agree with GoC conventions before settlement.
- **CM-SOP-019 Independent Price Verification and Valuation Adjustments:** run the monthly IPV, calculate variances and get Valuation Committee sign-off.
- **CM-SOP-024 CORRA Rate Setting and Interest Period Calculation for Loans and Swaps:** apply lookback, compound and reconcile to the index.
- **CM-SOP-036 Block Trade Allocation and Best Execution Review:** run pre-allocation and average pricing, and hold the quarterly best-ex committee.
- **CM-SOP-042 FX Forward Pricing and Client Spread Governance:** build points from the swap curve and apply the spread grid with approvals.

**Sources**

- https://www.canada.ca/en/department-finance/programs/financial-sector-policy/securities/securities-technical-guide/determining-bond-treasury-bill-prices-yields.html
- https://bankofcanada.ca/cal_clean_price
- https://www.bankofcanada.ca/2024/04/carr-reiterates-that-market-participants-with-cdor-based-loans-derivatives-or-securities-must-prepare-cdors-cessation-post-june-28-2024/
- https://www.bankofcanada.ca/wp-content/uploads/2021/11/recommended-terms-for-CORRA-based-loans-nov-2021.pdf
- https://www.bankofcanada.ca/wp-content/uploads/2023/07/best-practices-transitioning-loans-cdor-corra.pdf
- https://www.bankofcanada.ca/wp-content/uploads/2021/07/results-consultation-corra.pdf
- https://www.ifrs.org/issued-standards/list-of-standards/ifrs-13-fair-value-measurement/
- https://www.ciro.ca/rules-and-enforcement/dealer-rules

---

## 4. Payments

### 4.1 Canadian payment systems (verified status late 2026)

- **Lynx:** the high-value real-time gross settlement (RTGS) system, operated by Payments Canada and launched in 2021. It replaced the LVTS.
  - Settlement is final and irrevocable, in central bank money at the Bank of Canada.
  - It uses ISO 20022 messaging.
  - Operating hours are business days. Exchange opens about 00:30 ET and the client-payment cut-off is about 18:00 ET (verify the current Lynx operating schedule).
  - The Bank of Canada designates it a systemically important system.
- **ACSS (Automated Clearing Settlement System):** retail batch clearing for cheques, pre-authorised debits (PADs), automated funds transfers (AFT, payroll or direct deposit) and point-of-sale debit.
  - Net settlement happens the next business day at the Bank of Canada.
  - Governed by Payments Canada rules, for example Rule H1 for PADs, with a 90-day reimbursement right for unauthorised PADs on personal accounts (30 days for business accounts).
  - Designated a prominent payment system.
- **Real-Time Rail (RTR):** **launched Nov 9, 2026** for 24/7/365 real-time clearing and settlement with ISO 20022 data.
  - The Bank of Canada designated it a prominent payment system under the Payment Clearing and Settlement Act, effective Nov 8, 2026.
  - Eight participants were live at launch. The largest banks were not yet connected, and broad participation is expected over roughly the following year. One tracker cites a summer 2027 target for major institutions.
  - For JBFG, a reasonable fictional assumption is that it is in its onboarding and testing phase with a 2027 go-live.
- **Retail Payment Activities Act (RPAA):** the Bank of Canada supervises payment service providers. Registration opened Nov 2024 and the operational risk and safeguarding requirements took effect Sept 8, 2025. Banks are exempt, but their PSP partners and acquirer subsidiaries may not be.
- **Domestic e-transfer network:** a bank-set send limit is layered on network limits. Typical retail limits:

  | Window | Limit |
  |---|---|
  | Per transaction | $3,000 to $10,000 |
  | Rolling 24 hours | $3,000 to $10,000 |
  | Rolling 7 days | $10,000 to $20,000 |
  | Rolling 30 days | $20,000 to $40,000 |

  Business tiers run up to $25,000 per transaction. Fraud holds are applied to first-time recipients.

### 4.2 FX conversion markup (cross-border and card)

**Formulas**

- Customer rate = reference mid × (1 ± markup).
- **Card:** the network converts at its wholesale or network rate, and the issuer adds a foreign transaction fee. CAD billed = foreign amount × network rate × (1 + 2.5%).
- **Wire and cross-border EFT:** customer rate = mid ± spread. Spreads are tiered by amount; for example, retail sends under $10k carry a 1.5% to 3.0% spread.
- Fee revenue = CAD amount × markup.

**Ranges (from practice)**

| Channel | Markup or fee |
|---|---|
| Consumer credit and debit card foreign transaction fee | 2.5% (the common standard), 0% on premium "no FX fee" cards |
| Retail wire send, < $10k | 1.5% to 3.0% |
| Retail wire send, $10k to $100k | 0.5% to 1.5% |
| Commercial | 0.1% to 0.75% |
| Outgoing international wire, flat fee | $30 to $80 |
| Incoming wire | $15 to $20 |

**Conventions:** disclosure is under the Bank Act cost-of-borrowing and disclosure rules and the FCAC Financial Consumer Protection Framework (in force June 30, 2022). The FX rate and fees must be disclosed before the customer is bound.

### 4.3 Wire cut-offs (from practice)

| Wire type | Cut-off (ET) |
|---|---|
| Domestic Lynx, same day | 16:00 to 17:00 for branch or online; 17:30 for commercial |
| USD outgoing international, same day | 14:00 to 15:00 |
| Other currencies | Value T+1 or T+2, by currency cut-off (for example EUR 10:00 for same-day value is rarely possible) |

Payments after cut-off are value-dated the next business day. Sanctions holds stop the clock.

### 4.4 Chargebacks (generic card schemes)

**Timeline (generic, from practice)**

- The cardholder disputes the charge with the issuer. A typical window is 120 days from the transaction or expected delivery date, extendable to 540 days for some reason codes.
- The issuer files the chargeback within the scheme deadline.
- The acquirer and merchant have about 30 to 45 days to present representment evidence.
- Pre-arbitration and arbitration follow, each about 30 days.
- Credit card consumers can also rely on the Bank Act and Cost of Borrowing regulations for billing-error dispute processes on statements.

**Typical KPIs**

- Chargeback ratio = chargebacks / transactions per month. Scheme monitoring programs start around 0.65% to 1.0%.
- Win rate on representment: 30% to 45%.

### 4.5 Merchant discount rate (MDR)

**Formula:** MDR = interchange (paid to the issuer) + scheme or network fees (assessments) + acquirer margin.

- Interchange-plus pricing passes interchange and scheme fees through at cost, plus a fixed acquirer markup in bp and a per-transaction fee.
- Blended pricing charges a single rate.

**Canadian context**

- Code of Conduct for the Credit and Debit Card Industry in Canada (FCAC-administered, updated 2015, with 2024 revisions).
- The government announced, under federal commitments, lower small-business credit interchange from Oct 2024. Reductions run up to about 27% for eligible small merchants (under a sales threshold), bringing the weighted average credit interchange below about 1.4% for most. A 2025 commitment followed for an average of ≤1.25% for small businesses (verify).
- Debit interchange on the domestic debit network is a flat cents-per-transaction amount and very low.

**Ranges (from practice)**

| Component | Range |
|---|---|
| Credit interchange | 1.0% to 2.0% (premium cards higher) |
| Scheme fees | 0.10% to 0.15% |
| Acquirer margin | 0.10% to 0.50% + $0.05 to $0.15 per transaction |
| Domestic debit (all-in to merchant) | $0.05 to $0.15 per transaction |

### 4.6 Payment fraud scoring thresholds (from practice)

**Model**

- A real-time model scores each payment from 0 to 999, combining device, behaviour, beneficiary age, amount vs customer history, geolocation and mule-account indicators.

**Decision bands**

| Score | Action |
|---|---|
| < 500 | Approve |
| 500–799 | Step-up authentication (OTP or push) or delay |
| 800–899 | Hold for analyst review (target SLA 15 to 30 min; 2 h for e-transfer and wire) |
| ≥ 900 | Decline or block and contact the customer |

**Rules overlay**

- New payee + amount > $3,000 + first 24 hours after a credential change → hold.
- Cumulative outbound > 3× the 90-day average → review.
- Target metrics:
  - False-positive ratio 5:1 to 20:1
  - Detection rate (value) 60% to 80%
  - Alert rate 0.1% to 0.5% of transactions

**Suggested Juniper Bay SOPs (Payments)**

- **PAY-SOP-006 Lynx Payment Release and Cut-off Management:** release queues, handle liquidity and manage late-payment exceptions.
- **PAY-SOP-013 Real-Time Rail Participant Onboarding and Testing (Programme):** covers readiness, certification and the 24/7 operating model.
- **PAY-SOP-020 Card Dispute and Chargeback Processing:** intake, provisional credit, scheme filing and representment.
- **PAY-SOP-027 Payment Fraud Alert Triage and Customer Contact:** work score bands, review SLAs, release or return, and file mule reports.
- **PAY-SOP-034 Cross-border Payment FX Rate and Fee Disclosure:** set markup grids, disclose before binding, and handle complaints.

**Sources**

- https://www.payments.ca/canada-launches-real-time-rail-bringing-247-payment-infrastructure-national-economy
- https://www.payments.ca/canadas-real-time-rail-launch-confirmed-budget-2026
- https://www.bnnbloomberg.ca/business/economics/2026/11/09/payments-canada-launches-real-time-rail-payment-system/
- https://money.ca/banking/canada-real-time-rail-payments-banks
- https://clearingpost.com/insights/bank-of-canada-designates-the-real-time-rail-as-a-prominent-payment-system/
- https://www.payments.ca/systems-services/payment-systems/lynx-high-value-payment-system
- https://www.payments.ca/systems-services/payment-systems/automated-clearing-settlement-system-acss
- https://www.bankofcanada.ca/core-functions/retail-payments-supervision/
- https://www.canada.ca/en/financial-consumer-agency/services/industry/commissioner-guidance/code-conduct-credit-debit.html

---

## 5. AML/ATF and sanctions (FINTRAC / PCMLTFA)

### 5.1 Reporting thresholds and timelines (from FINTRAC guidance; FINTRAC pages returned 404 to the fetcher, verify the current URLs)

| Report | Trigger | Deadline |
|---|---|---|
| Suspicious Transaction Report (STR) | Reasonable grounds to suspect a transaction, or an attempted transaction, is related to ML/TF (or sanctions evasion since 2023 amendments); **no dollar threshold** | **As soon as practicable** after measures that enable the entity to establish reasonable grounds to suspect; FINTRAC expects prioritisation, with no fixed day count |
| Terrorist Property Report (TPR) | Property known or believed to be owned or controlled by or on behalf of a terrorist group or listed person | **Immediately**; also disclose to RCMP and CSIS |
| Listed Person or Entity Property Report (LPEPR) | Property of a person listed under sanctions (SEMA, JVCFOA) regulations | **Immediately** |
| Large Cash Transaction Report (LCTR) | Receipt of **CAD 10,000+** in cash in one transaction **or** multiple transactions totalling 10,000+ within **24 consecutive hours** (the 24-hour rule) by or on behalf of the same person or entity | **15 calendar days** |
| Large Virtual Currency Transaction Report (LVCTR) | Receipt of virtual currency equivalent to **CAD 10,000+** (single or 24-hour aggregate) | **5 working days** |
| Electronic Funds Transfer Report (EFTR) | **International** EFT of **CAD 10,000+** sent or received (single or 24-hour aggregate) on a client's behalf, where the entity initiates or is the final recipient | **5 working days** |
| Casino Disbursement Report | Casinos only, n/a | n/a |

**24-hour rule:** aggregate transactions in a 24-consecutive-hour window when they are conducted by, or on behalf of, the same person or entity, or for the same beneficiary. The entity chooses a fixed 24-hour window and documents it, for example 00:00–23:59 ET.

**Conventions**

- Exchange rate: use the Bank of Canada rate in effect the business day before the transaction, or the rate actually used.
- Record keeping: **5 years** from the date the record was created, or from account closure or the last business transaction for client ID and account records.
- Ministerial directives (for example the Iran, DPRK and Russia directive and advisory, July 2026) require all transactions to or from listed jurisdictions to be treated as high risk. Some require reporting.

### 5.2 Customer risk rating (CRR) methodology (from practice)

**Formula**

- CRR score = Σ (factor weight × factor score). Each factor is scored 1 (low), 3 (medium) or 5 (high).
- Overrides take precedence: PEP or HIO, a prior STR, negative news and listed-jurisdiction exposure each force High.

| Factor | Weight | Examples of high |
|---|---|---|
| Geography (residence, citizenship, transaction corridors) | 20–25% | FATF black or grey list, high-risk directives, sanctioned regions |
| Product and service | 15–20% | Correspondent banking, private banking, trade finance, virtual currency, cash-intensive accounts |
| Delivery channel | 10–15% | Non-face-to-face onboarding without strong verification, third-party introducers |
| Occupation and industry | 15–20% | MSBs, dealers in precious metals or stones, real estate, cash-intensive businesses, gaming, arms |
| Client type and structure | 10–15% | Complex ownership, trusts, nominee shareholders, bearer shares |
| PEP / HIO / family / close associate | 10–15% (or override) | Foreign PEP is always High |
| Behaviour (activity vs expected, prior alerts) | 10–15% | Repeated alerts, STR history |

**Bands (normalised to 1–5):** Low < 2.0, Medium 2.0–3.49, High ≥ 3.5. Some firms add Prohibited or Unacceptable.

**Periodic review frequency (from practice; the regulation requires risk-based ongoing monitoring and enhanced measures for high risk)**

| Rating | Review cycle |
|---|---|
| High | Every 12 months (some 6 months for correspondent and foreign PEP accounts) |
| Medium | Every 24–36 months |
| Low | Every 36–60 months, or event-driven |

**Basis**

- PCMLTFA and the PCMLTF Regulations require a compliance program of five elements: a compliance officer, policies, a risk assessment, ongoing training, and a two-year effectiveness review.
- Other requirements: client identification, PEP/HIO determination (for new accounts within 30 days of opening), beneficial ownership, ongoing monitoring and enhanced measures for high risk, and third-party determination.
- FINTRAC guidance covers the risk assessment and compliance program requirements.

### 5.3 Beneficial ownership

- Identify and take reasonable measures to confirm every individual who directly or indirectly owns or controls **25% or more** of a corporation or entity, plus the ownership and control structure and the directors and trustees.
- If none can be confirmed, verify the identity of the most senior managing officer and treat the client as higher risk.
- Since Oct 2024, reporting entities must report material discrepancies between their BO information and the federal corporate registry (ISC registry for CBCA corporations) to Corporations Canada (verify the in-force date).

### 5.4 Transaction monitoring alert scoring (from practice)

**Formula**

- Alert score = Σ (scenario base score × severity multiplier) + customer risk uplift (High +20%, PEP +25%) + network uplift (link to a prior STR subject).
- Scenarios include structuring (multiple cash deposits from $8,000 to $9,999 within 1 to 10 days), rapid in-out (≥ 80% of inbound moved out within 48 h), high-risk corridor wires, sudden velocity changes (> 3σ from the 90-day baseline), mule patterns, and round-dollar EFTs.

**Triage**

| Score | Action |
|---|---|
| < 40 | Auto-close with sampling QA at 5% |
| 40–69 | Level 1 review (SLA 10 business days) |
| ≥ 70 | Level 2 or case (SLA 30 days to decision) |

The STR goes "as soon as practicable" after reasonable grounds to suspect are established. A common internal target is a decision within 30 days of alert generation (FINTRAC criticises fixed day-count backlogs).

**Tuning:** below-the-line and above-the-line testing, at least annually. Productivity target: alert-to-case 10% to 25%, case-to-STR 20% to 50%.

### 5.5 Sanctions name screening (from practice)

**Algorithm**

- Fuzzy matching (Jaro-Winkler, Levenshtein, phonetic, transliteration) on name, plus secondary identifiers: date of birth, country and ID number.

**Thresholds**

| Screening | Threshold |
|---|---|
| Real-time payment screening | Name similarity ≥ 0.85 (85%) generates an alert |
| Customer screening | ≥ 0.80–0.85 |
| Low-risk products (tuning experiments) | Down to 0.90 |

- A strong secondary identifier mismatch, such as a DOB difference greater than 2 years, can auto-discount the alert.

**SLA**

- Payment hits are reviewed within 1 to 2 hours on business days.
- True matches are frozen. The entity reports to the RCMP (and CSIS for terrorism) under the Criminal Code s.83.1, and under SEMA, JVCFOA and the UN Act regulations. It also files the FINTRAC TPR or LPEPR.

**Lists:** Canadian consolidated autonomous sanctions list (Global Affairs Canada), Criminal Code listed entities (Public Safety), UN lists, and, by policy, OFAC, UK and EU lists.

**List update:** within 24 hours of publication.

### 5.6 Penalties and enforcement (changed 2026)

- The PCMLTFA amendments in the **Strengthening Canada's Immigration System and Borders Act (Bill C-12)** and the Budget 2025 Implementation Act received Royal Assent on **Mar 26, 2026**. They:
  - raise the administrative monetary penalties (AMPs) about 40-fold, reported as minor about $40k, serious about $4M and very serious about $20M per violation for entities, with the multi-violation cap tied to the greater of a dollar amount or 3% of gross global revenue (sources differ, verify)
  - make compliance agreements mandatory for prescribed violations
  - add compliance orders
  - expand FINTRAC's examination powers
  - require mandatory FINTRAC enrolment of all reporting entities (in force on a date fixed by order, not yet in force at last check)
- The new AMP framework applies to violations after Mar 26, 2026.

**Suggested Juniper Bay SOPs (AML/ATF)**

- **AML-SOP-003 Large Cash and Large Virtual Currency Transaction Reporting (24-hour Rule):** aggregate, validate and file within 15 calendar days or 5 working days.
- **AML-SOP-009 Electronic Funds Transfer Reporting:** identify international EFTs of $10k or more, set the initiator and final-recipient role, and file within 5 working days.
- **AML-SOP-015 Unusual Transaction Investigation and STR Filing:** handle alert → case → grounds-to-suspect decision → STR as soon as practicable.
- **AML-SOP-021 Customer Risk Rating and Periodic Review:** score, override, and run the review cycle by risk band.
- **AML-SOP-028 Sanctions Screening Alert Disposition and Asset Freezing:** discount fuzzy matches, escalate, freeze and report to RCMP, CSIS and FINTRAC.
- **AML-SOP-034 Beneficial Ownership Confirmation and Discrepancy Reporting:** identify 25% owners, confirm them and report registry discrepancies.

**Sources**

- https://fintrac-canafe.canada.ca/guidance-directives/guidance-directives-eng
- https://fintrac-canafe.canada.ca/notices-avis/notices-avis-eng
- https://fintrac-canafe.canada.ca/pen/3-eng
- https://www.dlapiper.com/en/insights/publications/2026/05/canadas-new-administrative-monetary-penalties-framework-under-the-pcmltfa
- https://www.dlapiper.com/insights/publications/2026/03/canada-aml-update-three-bills-make-major-amendments-to-the-pcmltfa
- https://www.mccarthy.ca/en/insights/blogs/techlex/canada-s-aml-reform-advances-bill-c-12-brings-hefty-penalties-and-higher-compliance-expectations-into-force
- https://www.blakes.com/insights/canada-s-new-anti-money-laundering-legislation-significantly-raises-penalties-and-adds-new-violation/
- https://www.blg.com/en/insights/2026/04/preparing-for-universal-enrolment-higher-penalties-and-fintrac-enforcement
- https://www.dlapiper.com/insights/publications/2026/07/fintrac-key-compliance-takeaways
- https://laws-lois.justice.gc.ca/eng/acts/P-24.501/ (PCMLTFA)
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/ (PCMLTF Regulations)

---

## 6. Commercial lending

### 6.1 Coverage and leverage ratios

**Formulas**

- **DSCR** = (EBITDA − cash taxes − unfunded capex − distributions or dividends) / (cash interest + scheduled principal). For commercial real estate: NOI / annual debt service.
- **Fixed charge coverage (FCCR)** = (EBITDA − unfunded capex − cash taxes − distributions) / (cash interest + scheduled principal + capital lease payments, plus rent for EBITDAR variants).
- **Senior leverage** = senior funded debt / EBITDA (trailing 12 months). Total leverage = total funded debt / EBITDA.
- Debt-to-tangible net worth = total liabilities / (equity − intangibles − amounts due from related parties).
- Current ratio = current assets / current liabilities.
- EBITDA adjustments are capped (for example non-recurring add-backs ≤ 10–15% of EBITDA). IFRS 16 lease treatment must be defined in the credit agreement, for example "frozen GAAP" or pre-IFRS 16.

**Typical covenant levels (from practice, mid-market)**

| Covenant | Level |
|---|---|
| DSCR or FCCR | ≥ 1.20x–1.25x (CRE ≥ 1.25x–1.40x) |
| Senior Debt/EBITDA | ≤ 2.75x–3.50x |
| Total Debt/EBITDA | ≤ 3.50x–4.50x |
| TL/TNW | ≤ 2.5x–3.0x |
| Current ratio | ≥ 1.20x |

Covenants are tested quarterly on a rolling 4-quarter basis. Annual audited or review-engagement statements are due within 120 days of year-end, and quarterly statements within 45–60 days.

### 6.2 Borrowing base for ABL

**Formulas**

- Borrowing base = (eligible A/R × advance rate) + (eligible inventory × advance rate, or % of NOLV) − reserves.
- Availability = min(facility limit, borrowing base) − outstandings − LCs.

**Eligible A/R** = gross A/R minus:

- invoices more than 90 days past invoice date (or 60 days past due)
- the cross-aging taint: all of a debtor's A/R if more than 50% of it is aged out
- contra accounts
- intercompany and affiliate receivables
- foreign debtors without credit insurance or an LC
- government receivables without assignment (the federal Financial Administration Act assignment rule)
- concentration excess (exposure to a single debtor above 15–25%)
- holdbacks and progress billings
- disputed balances, credits past 90 days

**Eligible inventory:** excludes work in progress (WIP), consigned, in-transit, obsolete or slow-moving stock, and stock at third-party locations without a landlord or bailee waiver.

**Canadian-specific priority payables reserve** covers amounts with deemed-trust or super-priority status ahead of the lender:

- unremitted source deductions (CPP, EI, income tax)
- GST/HST (deemed trust)
- WEPPA wage claims (up to $2,000 per employee)
- unpaid pension contributions and special payments (superpriority under the 2023 BIA/CCAA amendments)
- provincial employer health tax
- realty taxes
- rent reserve (2–3 months)
- 30-day goods supplier repossession rights under BIA s.81.1

**Advance rates (from practice)**

| Asset | Advance rate |
|---|---|
| Domestic investment-grade A/R | 85–90% |
| Other A/R | 75–85% |
| Insured foreign A/R | 80–90% |
| Inventory | 50–65% of cost, or 80–85% of NOLV (from appraisal) |
| Inventory sublimit | ≤ 50% of the borrowing base |

**Reporting:** monthly borrowing base certificate, weekly in tight liquidity. A field exam 1–2 times a year. An inventory appraisal annually.

### 6.3 Covenant compliance certificate

**Contents**

- Calculation tables showing each covenant, its required level, the actual result and pass/fail.
- An officer certification of no default.
- The reconciliation to the financials.

**Process**

1. The lender's account manager reviews the certificate within 10 business days.
2. A breach goes to the credit adjudication and special accounts route: waiver, amendment or reservation of rights.

### 6.4 Risk rating

- A 1–10 (or 22-notch) borrower risk rating (BRR) maps to a probability of default (PD) master scale. Investment grade is about BRR 1–4, where PD ≤ 0.40%.
- A facility risk rating (FRR) or LGD comes from collateral and seniority. Senior secured with real estate: LGD 20–35%. Unsecured: 45% (supervisory foundation level).
- Inputs: scorecard (quantitative 60–70%, qualitative 30–40%: management, industry, market position) plus overrides with notching limits.
- Rating review is at least annual, and higher-risk names are reviewed quarterly.
- **Basis:** OSFI Capital Adequacy Requirements (CAR) Guideline Chapter 5 (IRB) for AIRB banks, implementing Basel III final reforms in Canada from fiscal Q2 2023. The output floor phase-in was paused at 67.5% (OSFI deferred the increase, verify the schedule).

### 6.5 Loan pricing (RAROC)

**Formulas**

- Required rate = cost of funds (matched-term FTP, CORRA-based swap rate + liquidity premium) + expected loss + capital charge + operating cost + target margin.
- Expected loss (% p.a.) = PD × LGD (× EAD/limit for undrawn exposures, using the CCF).
- Capital charge = (economic or regulatory capital per $ of exposure) × (hurdle ROE − return on invested capital at the risk-free rate) / (1 − tax rate).
- RAROC = (revenue − funding cost − EL − opex − tax) / allocated capital. Approve if RAROC ≥ hurdle, for example 12–15% after tax. Relationship RAROC includes cross-sell (deposits, cash management, FX).

**Worked example:** FTP 3.40%, liquidity 0.15%, EL 0.5% × 40% = 0.20%, capital 8% × (13% − 3%) / 0.735 ≈ 1.09%, opex 0.45%, margin 0.25%. Required rate ≈ 5.54%, which is about CORRA + 2.10%.

### 6.6 CSBFP basics

The Canada Small Business Financing Program is a federal loss-sharing program under the Canada Small Business Financing Act, administered by ISED.

- **Eligibility:** businesses with gross annual revenue ≤ $10M.
- **Limits:** maximum $1.15M per borrower (verified). Term loans up to $1M (verified), of which at most $500k for equipment, leaseholds, intangibles and working capital (verify). A line of credit up to $150k (verified).
- **Fees:**
  - a 2% registration fee on term loans, which the lender pays to ISED and may recover from the borrower
  - a 1.25% annual administration fee on outstanding balances (verify)
- **Rate caps (verify current regulations):**
  - floating loans: prime + 3%
  - fixed loans: residential mortgage rate + 3%
  - lines of credit: prime + 5%
- **Loss sharing:** the government covers 85% of eligible losses on defaulted loans, subject to the lender's portfolio cap.
- **Security:** personal guarantees are limited to 25% of the original loan amount.

**Suggested Juniper Bay SOPs (Commercial lending)**

- **CL-SOP-007 Financial Covenant Testing and Compliance Certificate Review:** calculate, verify and manage breach escalation and waivers.
- **CL-SOP-014 ABL Borrowing Base Certificate Processing and Field Exam:** handle eligibility, reserves (including priority payables) and availability updates.
- **CL-SOP-021 Borrower Risk Rating Assignment and Annual Review:** score, override and approve under the rating governance.
- **CL-SOP-029 Commercial Loan Pricing and RAROC Approval:** run the pricing model and the exception pricing approval matrix.
- **CL-SOP-035 CSBFP Loan Origination, Registration and Claim:** check eligibility, register within the deadline (3 months, verify) and file claims on default.

**Sources**

- https://ised-isde.canada.ca/site/canada-small-business-financing-program/en/find-loan-your-small-business/about-program/helping-small-businesses-get-loans
- https://ised-isde.canada.ca/site/canada-small-business-financing-program/sites/default/files/documents/CSBFP-Guidelines-April-2024.pdf
- https://laws-lois.justice.gc.ca/eng/regulations/SOR-99-141/
- https://ised-isde.canada.ca/site/canada-small-business-financing-program/en/documentation-centre/canada-small-business-financing-act-comprehensive-review-report-2019-2024
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2026 (CAR)

---

## 7. Finance

### 7.1 General ledger (GL) close calendar (Oct 31 fiscal year end)

**Fiscal calendar**

- Q1 = Nov–Jan
- Q2 = Feb–Apr
- Q3 = May–Jul
- Q4 = Aug–Oct

Peer banks report quarterly results about 4–5 weeks after quarter-end (late Feb, late May, late Aug, early Dec). The annual report and MD&A follow in early December.

**Typical close calendar (business days, WD)**

| Working day | Activity |
|---|---|
| WD −3 to 0 | Pre-close: cut-off reminders, accrual estimates, intercompany confirmations |
| WD +1 | Sub-ledger close and system feeds |
| WD +2 | FX revaluation; accruals and prepaids; FTP; first hard close of sub-ledgers |
| WD +3 | Allocations (overhead and activity-based); intercompany reconciliation and eliminations |
| WD +4–5 | Consolidation; flash results to the CFO |
| WD +6–8 | Variance analysis; management reporting |
| WD +10–15 | Quarterly regulatory returns begin |
| Quarter end WD +20–25 | External reporting; Audit Committee |

**Controls:** balance sheet account reconciliation (monthly for high-risk accounts, quarterly for low-risk) with maker-checker; journal entry approval thresholds (for example > $1M needs a manager, > $25M needs the Controller); suspense-account aging (items over 30 days escalated).

### 7.2 Accruals

- Expense accrual = services received but not invoiced, estimated from the purchase order or contract. Reverse on day 1 of the next period.
- Interest accrual = principal × rate × days / day-count basis.
- Bonus accrual = YTD share of the expected pool (see §8).

**Materiality:** accrue items ≥ $50k–$250k by business unit. Smaller items go through on a cash basis under a documented policy.

### 7.3 Cost allocation and transfer of overhead

**Activity-based costing (ABC)**

- Cost pool → activity driver rate = pool cost / total driver volume.
- Allocate = driver rate × the consuming unit's volume.
- Example drivers: FTEs (HR), tickets or devices (IT), square footage (premises), transaction counts (operations), accounts opened (onboarding).

**Tiered allocation**

1. Step-down: support-to-support allocations.
2. Then to business segments.
3. Then to products.
4. Fully loaded vs direct-only views are both published.

**Overhead transfer to subsidiaries:** cost plus a mark-up (typically 5–10%) for transfer pricing. Basis: Income Tax Act s.247 and the OECD guidelines for cross-border allocations.

**Funds transfer pricing (FTP):** matched-maturity cost of funds plus liquidity premium charges and credits.

### 7.4 IFRS 9: effective interest rate (EIR) for loan fees

**Formulas**

- The EIR is the rate that exactly discounts estimated future cash payments and receipts over the expected life to the gross carrying amount.
- Net origination fees and directly attributable transaction costs are deferred and amortised through the EIR.
  - Commitment fees for loans likely to be drawn are deferred and included in the EIR.
  - Syndication fees retained are recognised immediately.
- Interest income = gross carrying amount × EIR for Stage 1 and 2. For Stage 3, use the amortised cost (net of ECL) × EIR.
- **ECL (expected credit loss):**
  - Stage 1: 12-month ECL = PD12 × LGD × EAD.
  - Stage 2: lifetime ECL after a significant increase in credit risk (SICR). Backstop: 30 days past due, or a PD increase relative to origination above a threshold.
  - Stage 3: credit-impaired, 90 days past due.
  - Use probability-weighted macroeconomic scenarios, for example base 50–60%, upside 10–20%, downside 20–30%, severe 5–10%.

**Worked example (EIR):** A $1,000,000 5-year loan at 6.00% with a $10,000 net fee. The carrying amount is $990,000, and the EIR solves to about 6.24%. The fee amortises into income over 5 years.

### 7.5 IFRS 9 hedge accounting (brief)

- **Types:**
  - Fair value hedges, for example fixed-rate loans or bonds hedged with pay-fixed swaps.
  - Cash flow hedges, for example floating funding hedged with receive-fixed swaps. The effective portion goes to OCI.
  - Net investment hedges of foreign operations.
- **IFRS 9 requirements:** an economic relationship, credit risk not dominating, a hedge ratio consistent with risk management, and documented at inception.
- **Canadian bank practice:** IFRS 9 permits an accounting-policy choice to keep applying IAS 39 hedge accounting. Canadian banks largely used this election, pending the IASB's macro-hedging project. Under IAS 39, the retrospective effectiveness band is 80–125%, tested by dollar-offset or regression (R² ≥ 0.80, slope −0.8 to −1.25).
- Interest rate benchmark reform (CDOR → CORRA) relief (IFRS 9 and IAS 39 Phase 2 amendments) allowed designations to be amended without discontinuation.

### 7.6 Segment reporting and FX translation

**Segment reporting (IFRS 8)**

- Operating segments follow the management approach: what the chief operating decision maker (CODM) reviews.
- Quantitative thresholds: a segment is reportable if it has ≥ 10% of combined revenue, of absolute profit or loss, or of assets.
- Reportable segments must cover ≥ 75% of external revenue.
- Typical Canadian bank segments: Canadian Personal and Business Banking; Commercial Banking; Wealth Management (and Insurance); Capital Markets; US or International; Corporate Support. Corporate Support holds treasury residuals and unallocated costs.
- Revenue is presented on a taxable equivalent basis (TEB, grossing up tax-exempt dividends) in segment results. This is a non-GAAP measure.

**FX translation (IAS 21)**

- Functional currency is set per entity.
- Monetary items are translated at the closing rate, with differences in P&L.
- Non-monetary items are at historical rates.
- For foreign operations: assets and liabilities at the closing rate, income and expense at the average rate (monthly average acceptable). Translation differences go to OCI (the cumulative translation adjustment, CTA) and are recycled on disposal.
- Rate source: the Bank of Canada daily single indicative rate (16:30 ET publication) or an internal WM/Reuters-style 16:00 London fix, by policy.

### 7.7 OSFI regulatory returns (names only)

Reported through the Regulatory Reporting System (RRS):

- **BCAR** (Basel Capital Adequacy Reporting)
- **LRR** (Leverage Ratio Return)
- **NCCF** (Net Cumulative Cash Flow)
- **LCR** (Liquidity Coverage Ratio)
- **NSFR** (Net Stable Funding Ratio)
- **Balance sheet (M4)** and **income statement (P3)** returns
- **Large exposures** return
- **Interest rate risk (IRRBB)** return
- **Basel market risk (FRTB) returns**
- **TLAC (Total Loss Absorbing Capacity)** return
- **Pillar 3 disclosures** (public)
- **Mortgage loan (A4/A2)** returns
- **D-SIB** supplementary returns

**Suggested Juniper Bay SOPs (Finance)**

- **FIN-SOP-002 Month-end and Quarter-end GL Close Calendar:** day-by-day tasks, owners and sign-offs.
- **FIN-SOP-010 Balance Sheet Account Reconciliation and Substantiation:** frequency by risk, maker-checker, aging escalation.
- **FIN-SOP-018 Activity-Based Cost Allocation Run:** refresh drivers, run the step-down and handle business unit challenges.
- **FIN-SOP-026 Loan Fee Deferral and EIR Amortisation:** classify fees, set up the EIR, true-up for prepayments.
- **FIN-SOP-031 Hedge Designation, Documentation and Effectiveness Testing:** inception documents, the monthly test and de-designation.
- **FIN-SOP-039 OSFI Regulatory Return Preparation and Attestation:** data sourcing, variance review and CFO attestation.

**Sources**

- https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/
- https://www.ifrs.org/issued-standards/list-of-standards/ifrs-8-operating-segments/
- https://www.ifrs.org/issued-standards/list-of-standards/ias-21-the-effects-of-changes-in-foreign-exchange-rates/
- https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns
- https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/

---

## 8. HR (total rewards)

### 8.1 Incentive pool funding

**Formulas**

- Bonus pool = Σ (target incentives of eligible employees) × business performance multiplier × risk adjustment factor × (Board or HR Committee discretion).
- Business performance multiplier: interpolated on a scorecard. For example, 50% weight on adjusted net income vs plan, 20% on ROE, 15% on efficiency ratio and 15% on client metrics (NPS). The multiplier runs from 0.0 below threshold (for example < 80% of plan), through 1.0 at target, to a cap of 1.25–1.50 at stretch.
- Risk adjustment: 0.80–1.10, set by CRO input on risk appetite breaches, audit and regulatory findings, and conduct events.
- Individual award = pool share allocated by business unit × individual performance rating multiplier (0–150%).

**Basis:** OSFI Corporate Governance Guideline (Board oversight of compensation). Banks also follow the FSB Principles for Sound Compensation Practices and the Implementation Standards, which OSFI expects D-SIBs to adhere to. Canadian D-SIBs disclose compliance in their proxy circulars.

### 8.2 Deferral, malus and clawback (FSB)

**Requirements**

- For senior executives and material risk takers (MRTs), defer **40–60%** of variable pay, and **≥ 60%** for the most senior or highest-paid.
- Deferral period **≥ 3 years**, vesting no faster than pro rata.
- A substantial portion, for example > 50%, is paid in shares or share-linked instruments (PSUs, RSUs and DSUs). Typical vesting: PSUs cliff-vest at 3 years with a performance multiplier of 0.75–1.25 against relative TSR.

**Malus and clawback**

- Malus reduces unvested awards.
- Clawback recovers vested or paid awards, for example over 2–3 years after vesting.
- Triggers: misconduct, restatement, material risk failure.

**Process:** an annual review by a risk, compensation and audit committee with second-line input.

### 8.3 Pay equity (federal Pay Equity Act)

**Requirements**

- The Act came into force **Aug 31, 2021** for federally regulated employers with 10+ employees, which includes banks.
- Employers had to post a **pay equity plan within 3 years (by Sept 3, 2024)**. Employers with 100+ employees, or unionised ones, must form a pay equity committee.
- Steps: identify job classes → determine gender predominance (≥ 60% one gender, or historical incumbency or stereotype) → value work (skill, effort, responsibility, working conditions) → calculate compensation → compare and close gaps.
- **Maintenance review and an updated plan every 5 years.** Annual statement to the Pay Equity Commissioner by June 30.
- Increases owed are phased in over 3–5 years.

**Formula (equal line method)**

1. Regress male job class compensation on job value points.
2. Each female class whose compensation is below the male line at the same points is owed the gap (predicted male compensation − female compensation).
3. Alternatively, use the equal average or proxy methods.

**Related:** the Employment Equity Act requires federally regulated private-sector employers to report pay gaps (pay transparency reporting from 2023). The Act was under modernisation review in 2024–2026.

### 8.4 Vacation accrual (Canada Labour Code, Part III)

**Entitlement (verified from practice and the 2019 amendments)**

| Completed service | Vacation | Vacation pay |
|---|---|---|
| 1 year | **2 weeks** | **4%** of wages for the year of employment |
| 5 years | **3 weeks** | **6%** |
| 10 years | **4 weeks** | **8%** |

**Monthly accrual (salaried)** = annual entitlement days / 12. For example, 15 days a year accrues 1.25 days a month. Bank policy typically exceeds the minimum, for example 3 weeks from start and 4 weeks at 5 years.

**Conventions**

- Vacation must be taken within 10 months after the end of the year of employment, unless deferred by written agreement.
- Accrued, unused vacation pay is owed on termination.
- There are 10 federal general holidays, including the National Day for Truth and Reconciliation (Sept 30).
- Personal leave: 5 days, of which 3 are paid. Medical leave: 10 days paid (since Dec 2022).

### 8.5 Defined benefit pension basics

**Formulas**

- Annual pension = accrual rate × years of credited service × best average earnings (best 3 or 5 consecutive years).
- Integrated (CPP step) design: annual pension = [1.3% × min(FAE, average YMPE) + 2.0% × max(0, FAE − average YMPE)] × service.
- The pension is capped at the ITA maximum per year of service. The DB limit is 1/9 of the money purchase limit: **2026 = $35,390 / 9 = $3,932.22** per year of service (2025: $3,756.67).
- Pension adjustment (PA, for RRSP room) for DB = 9 × benefit entitlement accrued in the year − $600.
- **Basis:**
  - Pension Benefits Standards Act, 1985 (federal; OSFI supervises federally registered plans, including bank plans)
  - Income Tax Act and Regulations s.8500–8520
  - Funding valuations are filed at least triennially, or annually when the solvency ratio is < 1.2. Solvency deficits are funded over 5 years (federal).
  - IAS 19 accounting.

**Typical (from practice):** Canadian bank DB plans for legacy employees use 1.3% to 2.0% accrual with indexing ad hoc or partial. New hires are often in hybrid or DC plans with employer match: 3–6% base plus a 50–100% match up to 3–6%.

**Suggested Juniper Bay SOPs (HR)**

- **HR-SOP-005 Annual Incentive Pool Funding and Risk Adjustment:** scorecard, CRO input, HR Committee approval and accrual.
- **HR-SOP-012 Deferred Compensation Grant, Vesting, Malus and Clawback:** identify MRTs, grant awards, apply malus and execute recovery.
- **HR-SOP-019 Pay Equity Plan Maintenance and Five-Year Review:** job class evaluation, comparison method, gap adjustments and the annual statement.
- **HR-SOP-024 Vacation Entitlement Accrual and Payout:** set entitlement by service, run the accrual and pay out on termination.
- **HR-SOP-030 Pension Enrolment, Service Crediting and Termination Options:** enrolment, buy-backs, commuted value and transfer.

**Sources**

- https://www.fsb.org/2009/04/principles-for-sound-compensation-practices-2/
- https://www.fsb.org/2009/09/fsb-principles-for-sound-compensation-practices-implementation-standards/
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/corporate-governance-guideline
- https://laws-lois.justice.gc.ca/eng/acts/P-4.2/ (Pay Equity Act)
- https://www.canada.ca/en/employment-social-development/services/labour-standards/reports/annual-vacations.html
- https://laws-lois.justice.gc.ca/eng/acts/L-2/ (Canada Labour Code, ss.183–195)
- https://laws-lois.justice.gc.ca/eng/acts/P-7.01/ (PBSA 1985)
- https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html

---

## 9. SOP structure, document hierarchy and title list

### 9.1 Document hierarchy (typical tier 1 bank)

1. **Charter or Framework.** Board-approved and enterprise-wide. Examples: the Enterprise Risk Management Framework and the Risk Appetite Framework. Reviewed every 1 to 3 years.
2. **Policy.** Senior management or a Board committee approves it. It says *what* must be achieved and *who* is accountable, for example the AML/ATF Policy or the Model Risk Policy. Reviewed annually or biennially. It maps to regulatory requirements: OSFI guidelines (E-13 Operational Risk, E-21 Operational Resilience, B-10 Third-Party Risk, B-13 Technology and Cyber, E-23 Model Risk) and FCAC.
3. **Standard.** Mandatory, measurable minimum requirements under a policy, for example the Customer Due Diligence Standard or the Valuation Standard. It is owned by the second line (risk) or a functional owner.
4. **Procedure or SOP.** *How*: step-by-step instructions to meet a standard, owned by the first line (business or operations). Reviewed every 12 to 24 months or on a trigger.
5. **Desk instruction, job aid, work instruction or playbook.** System-level keystrokes and screen guides.
6. **Supporting artefacts:** forms, templates, calculation methodologies, parameter schedules (confidential; for example thresholds, rates and weights, often separately approved and version-controlled), RACI matrices and process maps.

A lower document cannot weaken a higher one. Deviations need a documented exception or dispensation with risk acceptance, an expiry date and an approver.

### 9.2 Anatomy of a well-formed SOP

1. **Document control block:** ID, title, version, owner (accountable executive), author, approver(s), effective date, next review date, classification (Internal or Confidential), and the parent policy or standard.
2. **Purpose:** one or two sentences.
3. **Scope:** in scope and out of scope (entities, products, channels, jurisdictions).
4. **Definitions and acronyms.**
5. **Roles and responsibilities:** a RACI table, with maker and checker roles named. This includes the first line, the second line (oversight) and the third line (Internal Audit, not operational).
6. **Prerequisites and inputs:** system access, data, forms, approvals, cut-off times.
7. **Procedure steps:** numbered, one action per step, with decision points, SLAs and system references. Optionally a swim-lane process map.
8. **Controls:** a key control table with control ID, description, type (preventive or detective, manual or automated), frequency, owner, evidence, and maker-checker or four-eyes thresholds. Each control maps to the risk and control self-assessment (RCSA).
9. **Exceptions and escalation:** who can approve deviations, escalation matrix, timelines.
10. **Records and retention:** what is retained, where, and for how long. Examples: FINTRAC records 5 years, CIRO books and records 7 years, tax 6 years under the ITA, corporate records under the Bank Act.
11. **Metrics and KPIs or KRIs:** volumes, SLA attainment, error rates, aging, with thresholds (green, amber, red).
12. **Related documents:** parent policy and standard, related SOPs, methodology documents, regulatory references.
13. **Training requirements.**
14. **Revision history:** version, date, author, change summary, approver.
15. **Appendices:** forms, templates, worked examples, the system screen guide.

**Calculation methodology documents** (a separate type, often an appendix or companion) contain:

- purpose
- formula
- variable definitions and data sources
- conventions (day count, rounding, timing)
- regulatory basis
- a worked example
- model or EUC classification (under OSFI E-23 if a model)
- a validation and testing record
- the owner and the parameter schedule reference

### 9.3 SOP title list (54 titles, excluding retail branch, treasury and core risk)

**Wealth management (10)**

1. Client Onboarding and KYC Collection for Investment Accounts
2. KYC Periodic Refresh and Trigger-Event Updates
3. Suitability Determination and Unsuitable Trade Escalation
4. Fee-Based Account Billing, Householding and Fee Corrections
5. Registered Plan Contributions, Over-contribution and Deregistration
6. RRIF Conversion, Minimum Payment Setup and Withholding
7. RESP Grant Application, Reconciliation and Educational Assistance Payment (EAP) Processing
8. Account Transfers In and Out (ATON) Processing
9. Margin Monitoring, Call Issuance and Forced Liquidation
10. Vulnerable Client, Trusted Contact Person and Temporary Hold

**Insurance (5)**

11. Creditor Insurance Enrolment, Premium Calculation and Refund
12. Creditor and Life Claim Adjudication and Appeals
13. IFRS 17 Quarter-end Measurement and CSM Roll-forward
14. LICAT Calculation and Capital Management Reporting
15. Reinsurance Bordereau Preparation and Settlement

**Capital markets (10)**

16. Trade Capture, Confirmation and Affirmation (T+1)
17. Daily Mark-to-Market and P&L Attribution Sign-off
18. Independent Price Verification and Valuation Reserves
19. New Product Approval for Traded Products
20. Block Order Allocation and Average Pricing
21. Best Execution Monitoring and Annual Review
22. CORRA Fixing, Interest Calculation and Rate Reset
23. Collateral Management and Margin Calls (Derivatives CSA)
24. Trader Mandate and Limit Breach Escalation
25. Research and Restricted List and Information Barrier Management

**Payments (8)**

26. High-Value Payment (Lynx) Release and Liquidity Queue Management
27. Outgoing International Wire Processing and Repair
28. Real-Time Rail Readiness and 24/7 Operations Runbook
29. Pre-Authorised Debit Disputes and Reimbursement Claims
30. Card Dispute, Chargeback and Representment
31. Payment Fraud Alert Triage and Recovery (Including Mule Accounts)
32. Merchant Onboarding and Pricing (Acquiring)
33. Payment Returns, Recalls and Unapplied Funds

**AML/ATF and sanctions (8)**

34. Large Cash and Large Virtual Currency Transaction Reporting
35. Electronic Funds Transfer Reporting
36. Unusual Activity Investigation and Suspicious Transaction Reporting
37. Terrorist and Listed Person Property Freezing and Reporting
38. Customer Risk Rating and Enhanced Due Diligence
39. PEP/HIO Determination and Senior Management Approval
40. Sanctions Screening List Management and Alert Disposition
41. Beneficial Ownership Confirmation and Registry Discrepancy Reporting

**Commercial lending (6)**

42. Commercial Credit Application, Adjudication and Delegated Authority
43. Financial Covenant Testing and Compliance Certificate Review
44. ABL Borrowing Base Monitoring and Field Examination
45. Borrower Risk Rating and Annual Credit Review
46. Watchlist, Special Accounts Transfer and Workout
47. CSBFP Loan Registration, Reporting and Claim Submission

**Finance (5)**

48. Month-end and Quarter-end Close Calendar and Sign-off
49. Balance Sheet Reconciliation and Suspense Account Clearance
50. Manual Journal Entry Preparation and Approval
51. Cost Allocation and Overhead Transfer Run
52. OSFI Regulatory Return Preparation, Review and Attestation

**HR (2+)**

53. Annual Incentive Pool Funding, Allocation and Deferral Administration
54. Pay Equity Plan Maintenance and Five-Year Review

**Optional extras:** Vacation Entitlement Accrual and Payout; Malus and Clawback Execution; Leaver and Mover Access Revocation (joint HR and IT).

**Sources (SOP structure):** structure is drawn from standard bank governance practice and OSFI guidelines:

- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/operational-risk-management-resilience-guideline-e-21
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/corporate-governance-guideline

---

## Uncertain or changed in 2025-2026

**Changed or confirmed**

- **RRSP and TFSA 2026 (verified, CRA):**
  - RRSP dollar limit: $33,810 for 2026 and $35,390 for 2027.
  - TFSA: $7,000 for 2026, unchanged. Indexing could bump it to $7,500 in 2027 (not yet published).
  - YMPE 2026: $74,600.
  - The DB limit for 2026 is $3,932.22 (1/9 of the MP limit).
- **FHSA:** unchanged at $8,000 a year and $40,000 lifetime. Not indexed.
- **Real-Time Rail launched Nov 9, 2026** with 8 participants and no major banks yet. It was designated a prominent payment system effective Nov 8, 2026. Major-bank connection is expected through 2027 (one source says summer 2027). JBFG should be "in onboarding".
- **PCMLTFA penalties overhaul:** Bill C-12 (Strengthening Canada's Immigration System and Borders Act) and the Budget 2025 Implementation Act received Royal Assent on Mar 26, 2026. Results:
  - AMPs about 40× higher (reported tiers about $40k, $4M and $20M per violation)
  - mandatory compliance agreements and compliance orders
  - the expanded examination power
  - **mandatory FINTRAC enrolment, in force on a date fixed by order (not yet confirmed in force)**
  - Sources conflict on the multi-violation cap (3% of gross global revenue vs income). Verify against the statute.
- **FINTRAC advisory (July 2026):** treat Iran, DPRK and Russia-linked transactions as high risk, with Iran-linked transactions reportable.
- **Total cost reporting (CRM3)** for investment funds took effect Jan 1, 2026. The first full annual reports, with fund expenses in dollars, arrive in early 2027.
- **RPAA:** PSP supervision requirements fully in force from Sept 8, 2025.
- **Card interchange:** small-business interchange reductions began Oct 2024. A further commitment in 2025 targets small-merchant averages. Verify the exact figures before citing them.

**Uncertain (verify before publishing as fact)**

- FINTRAC report deadlines (LCTR 15 calendar days; EFTR and LVCTR 5 working days; STR "as soon as practicable"). These are from knowledge, because the FINTRAC pages returned 404 to the fetcher in this session. They are believed unchanged.
- CIRO equity margin price bands ($2.00 / $1.75 / $1.50) are from the legacy IIROC rules carried into CIRO Rule 5300. LSERM at 30% is verified.
- CSBFP details: the $500k sub-cap, the 2% registration fee, the 1.25% administration fee and the rate caps were not verified in this session. The $1.15M, $1M and $150k limits were verified.
- Quebec RRSP withholding: the provincial rate is 14% (since 2023), but some sources still show 15–16%.
- ISDA CDOR → CORRA fallback spread values (1M about 29.547 bp, 3M about 32.138 bp) are from memory.
- Beneficial ownership discrepancy reporting to Corporations Canada: confirm the in-force date and scope.
- OSFI Basel III output floor: the phase-in was paused at 67.5%. Confirm the current schedule for fiscal 2026–2027.
- Lynx operating hours and exact cut-offs: confirm against the current Payments Canada schedule.
- The OSFI E-23 Model Risk guideline's revised version takes effect May 2027. Treat it as "in transition" in late 2026.
- Employment Equity Act modernisation (pay transparency changes) may be pending. Do not state new requirements as in force.
