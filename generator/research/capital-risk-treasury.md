# Capital, liquidity, risk and treasury calculation methods: Canadian D-SIB reference

Research seed for the fictional Juniper Bay Financial Group (JBFG): Toronto, designated D-SIB, fiscal year ends October 31, "today" is late 2026 (fiscal 2027 Q1 has just begun). The guideline descriptions are paraphrased. Numbers marked **[verify]** come from memory or secondary sources and were not checked against the primary text in this pass.

Conventions used throughout:

- Amounts are in CAD unless stated. Ratios are given in per cent, rates in basis points (bps).
- Regulatory reporting is quarterly: Q1 ends Jan 31, Q2 Apr 30, Q3 Jul 31, Q4 Oct 31.
- OSFI guideline versions are named by year (for example "CAR 2026"). They usually take effect at the start of a fiscal quarter (Nov 1 or Feb 1 for October year-end banks), or on May 1 for liquidity.
- `N()` is the standard normal CDF and `G()` is its inverse.

## OSFI guidelines referenced (what each governs)

| Guideline | What it governs |
|---|---|
| **CAR** (Capital Adequacy Requirements) | Risk-based capital for banks: capital definition, minimums and buffers, credit RWA (standardized and IRB), securitization, CCR (SA-CCR), CVA, market risk (FRTB), operational risk, and the output floor. Republished yearly. CAR 2026 is in force; CAR 2027 (dated Sept 10, 2026) takes effect Nov 2026 or Jan 2027 depending on fiscal year. |
| **LR** (Leverage Requirements) | Leverage ratio: Tier 1 capital over a leverage exposure measure, the 3% minimum and the D-SIB buffer. |
| **TLAC** (Total Loss Absorbing Capacity) | D-SIB minimum TLAC ratio and TLAC leverage ratio, and which bail-in instruments qualify. A 2027 draft (Sept 2026) mainly concerns legal opinions for foreign-law instruments and takes effect May 1, 2027. There is also a parent-only (solo) TLAC framework. |
| **LAR** (Liquidity Adequacy Requirements) | LCR, NSFR and NCCF, intraday and other monitoring tools. LAR 2026 has applied since May 1, 2026. A 2027 draft is proposed for May 1, 2027. |
| **B-6** (Liquidity Principles) | Liquidity risk management principles: governance, contingency funding plan, stress testing, intraday liquidity. |
| **B-12** (Interest Rate Risk Management) | IRRBB: the six standard shocks, EVE and NII measurement, behavioural assumptions, and disclosure. |
| **B-20** (Residential Mortgage Underwriting) | Mortgage underwriting: the minimum qualifying rate (stress test) for uninsured loans, LTV and HELOC limits, and income verification. Works alongside the portfolio loan-to-income (LTI) limit. |
| **B-2** (Large Exposure Limits) | D-SIB single-counterparty and connected-group exposure limits, set against Tier 1 capital. |
| **B-13** (Technology and Cyber Risk Management) | Technology and cyber governance, resilience and incident management. |
| **B-10** (Third-Party Risk Management) | Outsourcing and vendor risk across the third-party lifecycle. |
| **B-15** (Climate Risk Management) | Climate governance, scenario analysis and climate disclosure. |
| **E-21** (Operational Risk Management and Resilience) | Operational risk framework: taxonomy, RCSA, KRIs, loss data, and operational resilience (critical operations, impact tolerances). |
| **E-23** (Model Risk Management) | Enterprise model lifecycle, including AI and ML: inventory, risk tiering, validation and monitoring. The final 2027 version applies to all FRFIs from May 1, 2027. |
| **E-18** (Stress Testing) | Enterprise stress-testing programme: scenario design, reverse stress testing, governance. |
| **E-19** (ICAAP) | Internal Capital Adequacy Assessment Process: internal capital targets, risks not covered by Pillar 1, and capital planning. |
| **IFRS 9 Financial Instruments and Disclosures** (OSFI guideline) | OSFI's expectations on ECL for D-SIBs: governance, use of reasonable forward-looking information, limited use of practical expedients, and experienced credit judgement. |
| **Guide to Intervention** | The staged supervisory ladder (Stage 0 to 4) that is triggered when an institution falls below its targets. |

---

## 1. Capital

### Formula

```text
CET1 ratio          = CET1 capital / Total RWA
Tier 1 ratio        = (CET1 + Additional Tier 1) / Total RWA
Total capital ratio = (Tier 1 + Tier 2) / Total RWA

CET1 capital = Common shares + Retained earnings + AOCI (eligible) + qualifying minority interest
               - Regulatory adjustments (deductions)

Total RWA   = Credit RWA + CCR RWA + CVA RWA + Market RWA (12.5 x capital) + Operational RWA (12.5 x ORC)
              (with output floor applied, see below)

Output floor: Floored RWA = max( RWA_internal_models , 67.5% x RWA_standardized_equivalent )
              (Canada applies the floor through a floor adjustment to RWA)

Leverage ratio       = Tier 1 capital / Leverage exposure measure
TLAC ratio           = (Tier 1 + Tier 2 + Other TLAC instruments, i.e. bail-in senior debt) / RWA
TLAC leverage ratio  = Available TLAC / Leverage exposure measure
```

**IRB risk-weight function, corporate, sovereign and bank exposures:**

```text
R  = 0.12 x (1 - e^(-50 PD)) / (1 - e^(-50))  +  0.24 x [1 - (1 - e^(-50 PD)) / (1 - e^(-50))]
     SME firm-size adjustment: R_SME = R - 0.04 x (1 - (S - 7.5)/67.5), with S = annual sales in CAD millions clamped to [7.5, 75]   [verify CAD bounds]
     Large financial institutions (assets >= CAD 150B [verify] / unregulated FIs): R x 1.25 (AVC multiplier)
b  = (0.11852 - 0.05478 x ln(PD))^2                                   (maturity adjustment)
K  = [ LGD x N( G(PD)/sqrt(1-R) + sqrt(R/(1-R)) x G(0.999) ) - PD x LGD ]
     x (1 + (M - 2.5) x b) / (1 - 1.5 x b)
RWA = K x 12.5 x EAD
```

**IRB retail (no maturity adjustment):**

```text
K = LGD x N( G(PD)/sqrt(1-R) + sqrt(R/(1-R)) x G(0.999) ) - PD x LGD
Residential mortgages:          R = 0.15
Qualifying revolving retail:    R = 0.04
Other retail:                   R = 0.03 x (1 - e^(-35 PD))/(1 - e^(-35)) + 0.16 x [1 - (1 - e^(-35 PD))/(1 - e^(-35))]
RWA = K x 12.5 x EAD
Defaulted exposures: K = max(0, LGD - BEEL)
```

### Variables

- **PD**: one-year probability of default, through-the-cycle or hybrid calibration.
- **LGD**: downturn loss given default.
- **EAD**: exposure at default, equal to drawn balance plus CCF times undrawn.
- **M**: effective maturity in years, floored at 1 and capped at 5 (F-IRB uses a fixed 2.5 years, or 0.5 for repo-style transactions).
- **R**: asset correlation.
- **b**: maturity adjustment.
- **S**: borrower sales.
- **BEEL**: best estimate of expected loss.

Regulatory adjustments (CET1 deductions) include:

- goodwill and other intangibles, net of deferred tax liabilities
- deferred tax assets that depend on future profitability
- the cash flow hedge reserve, which is reversed
- the IRB shortfall of allowances below expected loss
- gains or losses on own credit (fair-valued liabilities)
- defined-benefit pension fund net assets
- investments in own shares
- threshold deductions for significant investments in financial institutions, mortgage servicing rights and temporary-difference DTAs (each above 10% of CET1, and above 15% in aggregate)

### Conventions

- **Standardized approach (Basel III final).** External-rating risk weights apply to corporates and banks. Real estate risk weights depend on LTV, with categories for general residential, income-producing residential and commercial. Mortgages insured by CMHC or a private insurer get the sovereign-guaranteed treatment on the insured portion. A 100% risk weight applies to unrated corporates (an SME treatment is available). Retail gets 75%, and transactor QRRE 45%. CCFs for commitments include 10% for unconditionally cancellable retail (OSFI kept a non-zero CCF), 40% for other commitments and 50% for NIF/RUF.
- **IRB input floors.**
  - PD floor: 0.05% for corporate and retail, 0.10% for QRRE revolvers.
  - A-IRB LGD floors: 25% unsecured corporate, 50% retail QRRE, and 10% for residential mortgages. OSFI has historically required a 10% LGD floor on Canadian residential mortgages **[verify current level]**.
  - Large corporates (consolidated revenue above CAD 750M) are restricted to F-IRB. F-IRB supervisory LGDs are 40% senior unsecured non-FI, 45% FI and 75% subordinated.
  - Equity exposures move to the standardized approach.
  - The Basel II 1.06 scaling factor is removed.
- **Output floor.** OSFI phased it in at 65% (fiscal Q2 2023), then 67.5% (fiscal Q1 2024). Further steps (70% for 2025, 72.5% for 2026) were delayed in July 2024 and paused indefinitely in February 2025. CAR 2027 keeps 67.5% "until further notice", with at least two years' notice before any increase. Newly approved IRB banks start at a 90% floor.
- **Minimums and buffers (D-SIB).**
  - Pillar 1 minimums: CET1 4.5%, Tier 1 6.0%, Total 8.0%.
  - Capital conservation buffer: 2.5% (CET1).
  - D-SIB surcharge: 1.0% (CET1, applied through the conservation buffer).
  - Countercyclical buffer: 0% in Canada, with foreign jurisdictions' buffers applied pro rata.
  - Resulting supervisory targets: CET1 8.0%, Tier 1 9.5%, Total 11.5%, plus the DSB.
- **Domestic Stability Buffer (DSB).** A Pillar 2 buffer met with CET1. It is set every June and December and is the same for all D-SIBs. A breach triggers a remediation plan rather than automatic distribution restrictions.
  - **The DSB was cut from 3.5% to 3.0% effective June 19, 2026, and its range was narrowed from 0-4% to 0-3%.**
  - The all-in D-SIB CET1 expectation is now **11.0%** (Tier 1 12.5%, Total 14.5%).
- **Leverage.** The minimum is 3.0%, plus a 0.5% D-SIB leverage buffer (made up of Tier 1), for an expected **3.5%**. The exposure measure covers on-balance sheet exposures, derivatives (SA-CCR replacement cost and PFE with alpha 1.4), securities financing transactions and off-balance sheet items at CCFs (floored at 10%).
- **TLAC.**
  - Risk-based minimum: 21.5% of RWA plus the DSB, so **24.5%** at a 3.0% DSB. The solo (parent) TLAC minimum is also 21.5%.
  - TLAC leverage minimum: **7.25%** **[verify; long-standing figure]**.
  - Eligible "Other TLAC" is bail-in-able senior debt with more than 365 days to maturity, issued under the Canadian bail-in regime.

### Basis

CAR sets the risk-based capital rules. Chapter 1 covers the minimums, buffers, D-SIB surcharge, DSB, output floor and targets; chapter 2 covers capital definitions and deductions; chapters 3 to 9 cover operational, credit (SA and IRB), securitization, CCR, CVA and market risk. The Leverage Requirements guideline sets the leverage ratio. The TLAC guideline sets the bail-in loss-absorbing requirements. The DSB is set by OSFI decision, published twice a year.

### Typical parameter ranges and internal targets

| Measure | Regulatory | Typical D-SIB actual (2025-26) | Plausible internal target or management buffer |
|---|---|---|---|
| CET1 | 11.0% all-in | 12.8-13.8% | Target 12.0-12.5%; management buffer 100-150 bps over 11.0%; early-warning trigger 11.75% |
| Tier 1 | 12.5% | 14.2-15.5% | AT1 stack about 1.5% of RWA (LRCNs, preferred shares) |
| Total capital | 14.5% | 16-18% | Tier 2 about 2% of RWA |
| Leverage | 3.5% | 4.2-4.6% | Target at least 4.0% |
| TLAC | 24.5% | 27-31% | Target at least 26.5% |
| TLAC leverage | 7.25% | 8.3-9.2% | Target at least 8.0% |
| RWA density (RWA / total assets) | n/a | 30-38% | n/a |
| Output floor binding? | n/a | Generally not binding at 67.5% | Monitor headroom at 72.5% (the paused trajectory) |

### Suggested Juniper Bay SOPs

- **CAP-01 Regulatory Capital Calculation and BCAR Filing.** Quarterly CET1, Tier 1 and Total capital build, including deductions, the output floor and the OSFI BCAR return.
- **CAP-02 IRB RWA Engine Run and Floor Check.** Monthly IRB run (PD, LGD, EAD, M inputs), with input-floor checks and standardized parallel run.
- **CAP-03 Capital Buffer and DSB Change Management.** Procedure for re-basing targets when OSFI changes the DSB (June/December decisions).
- **CAP-04 Leverage and TLAC Monitoring.** Monthly leverage exposure measure, TLAC eligibility tracking and the bail-in debt maturity ladder.

### Sources

- OSFI CAR 2027 chapter 1: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2027-chapter-1-overview-risk-based-capital-requirements
- OSFI CAR 2026: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-guideline-2026
- OSFI Domestic Stability Buffer: https://www.osfi-bsif.gc.ca/en/supervision/financial-institutions/banks/domestic-stability-buffer
- OSFI DSB decision summary June 2026: https://www.osfi-bsif.gc.ca/en/supervision/financial-institutions/banks/domestic-stability-buffer/domestic-stability-buffer-decision-summary-note-june-2026
- OSFI TLAC guideline 2027: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/total-loss-absorbing-capacity-tlac-guideline-2027
- OSFI solo TLAC framework: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/parental-stand-alone-solo-tlac-framework-domestic-systemically-important-banks-sibs
- OSFI remarks on output floor pause: https://www.osfi-bsif.gc.ca/en/news/angie-radiskovic-assistant-superintendent-chief-strategy-risk-officer-delivers-remarks-osfis
- Investment Executive, output floor freeze: https://www.investmentexecutive.com/news/osfi-puts-capital-hike-on-hold-indefinitely/
- BNN Bloomberg, DSB to 3%: https://www.bnnbloomberg.ca/business/2026/06/19/federal-banking-regulator-osfi-lowers-domestic-stability-buffer-to-3/
- BIS, IRB risk weight functions (CRE31): https://www.bis.org/basel_framework/chapter/CRE/31.htm
- BIS, An Explanatory Note on the Basel II IRB Risk Weight Functions: https://www.bis.org/bcbs/irbriskweight.pdf

---

## 2. Liquidity

### Formula

```text
LCR  = Stock of unencumbered HQLA / Total net cash outflows over the next 30 calendar days  >= 100%
HQLA = L1 + 0.85 x L2A + 0.50 x L2B (0.75 for eligible RMBS)
       subject to: L2 (after haircut) <= 40% of HQLA; L2B <= 15% of HQLA (via the adjustment formula)
Net cash outflows = Sum(outflow balance_i x run-off rate_i)
                    - min( Sum(inflow_j x inflow rate_j), 75% x Total outflows )

NSFR = Available Stable Funding / Required Stable Funding  >= 100%
ASF  = Sum(liability or capital_i x ASF factor_i)
RSF  = Sum(asset_j x RSF factor_j) + Sum(off-balance sheet_k x RSF factor_k)

NCCF (per time bucket t, by currency and consolidated):
  Cumulative net cash flow(t) = Sum over buckets <= t of (contractual and behavioural inflows - outflows)
                                + unencumbered liquid assets (after haircut)
  Survival horizon = first bucket t where cumulative NCCF < 0 (in weeks or months)

Intraday (BCBS 248 monitoring tools):
  Daily maximum intraday liquidity usage = max over the day of cumulative (payments sent - payments received)
  Available intraday liquidity at start of day; total payments; time-specific obligations; throughput (% of payments settled by hour h)
```

### Variables and factors

LCR HQLA:

- Level 1 (0% haircut): cash, central bank reserves, Government of Canada and provincial securities, and NHA MBS (OSFI treats them as Level 1 given the federal guarantee).
- Level 2A (15% haircut): for example PSE and corporate debt rated AA- or better, and covered bonds.
- Level 2B (50% haircut): lower-rated corporates and equities.

LCR outflow run-off rates (Basel baseline; OSFI's LAR uses finer Canadian categories):

| Category | Run-off |
|---|---|
| Retail stable deposits (CDIC-insured, established relationship or transactional account) | 5% (Basel allows 3%; OSFI uses 5% **[verify]**) |
| Retail less stable deposits | 10% |
| Higher-risk retail (high-rate, uninsured large balances, brokered or partnership, rate-sensitive) | 10-40% under OSFI categories **[verify specific values]** |
| Operational deposits | 25% (insured portion 5%) |
| Non-operational, non-financial corporates, sovereigns, PSEs | 40% (20% if fully insured) |
| Non-operational, financial institutions | 100% |
| Secured funding against Level 1 / Level 2A / Level 2B / non-HQLA (non-central-bank counterparty) | 0% / 15% / 50% / 100% (25% with domestic sovereign or PSE counterparty) |
| Undrawn credit facilities: retail / non-financial corporate / liquidity facilities to corporates / banks / other FIs | 5% / 10% / 30% / 40% / 40-100% |
| Derivatives | Net contractual outflows plus a 24-month lookback for collateral flows (largest 30-day net collateral flow) |
| Rating downgrade | Collateral called by a 3-notch downgrade |

LCR inflows:

- Performing retail and wholesale non-financial loans count at 50% of contractual inflow.
- Loans to financial institutions count at 100%.
- Inflows are capped at 75% of total outflows.

NSFR ASF factors:

| Factor | Funding source |
|---|---|
| 100% | Regulatory capital and other liabilities with maturity of 1 year or more |
| 95% | Stable retail and SME deposits |
| 90% | Less stable retail and SME deposits |
| 50% | Funding under 1 year from non-financial corporates, sovereigns, PSEs and MDBs; operational deposits; 6-12 month funding from FIs |
| 0% | Other funding under 6 months from FIs, and other liabilities |

NSFR RSF factors:

| Factor | Asset |
|---|---|
| 0% | Cash and central bank reserves |
| 5% | Unencumbered Level 1 |
| 10% / 15% | Under-6-month loans to FIs secured by Level 1 / other |
| 15% | Level 2A |
| 50% | Level 2B; loans under 1 year to non-FIs; operational deposits at other banks |
| 65% | Unencumbered residential mortgages and loans over 1 year with risk weight of 35% or less |
| 85% | Other performing loans over 1 year with risk weight above 35%; non-HQLA securities; physically traded commodities |
| 100% | Encumbered for 1 year or more, non-performing, fixed assets, and derivative assets net of liabilities |

Other NSFR treatment:

- Gross derivative liabilities attract a 5% RSF (national discretion; OSFI's level is **[verify]**).
- Off-balance sheet commitments carry 5% of the undrawn amount.
- Canadian specifics: insured mortgages in NHA MBS sold to the Canada Mortgage Bond programme get an interdependent asset-liability treatment **[verify]**.

### Conventions

- The LCR is reported monthly to OSFI (on a consolidated basis, and monitored for CAD, USD and significant currencies). The NSFR is reported quarterly.
- The NCCF is OSFI's own supervisory survival-horizon metric. It is reported monthly, with weekly buckets for the first 4 weeks and monthly buckets out to 12 months. It is produced consolidated and by major currency. Demand deposits run off weekly in month 1 and monthly afterwards. Small-business deposits are capped at CAD 5M per account. OSFI uses NCCF results to judge whether the survival horizon is adequate; there is no published hard minimum.
- **LAR 2026** (effective May 1, 2026) made these changes:
  - It refined partnership (deposit broker or intermediary) deposits by insured status, transactional status and the client's relationship with the intermediary.
  - It merged the retail structured note categories, treating them like term deposits managed by an unaffiliated third party.
  - It clarified how to measure autocallable note maturity.
  - It clarified when contingent funding obligations apply.
  - It simplified the definition of retail rate-sensitive deposits.
  - A LAR 2027 draft would take effect May 1, 2027.

### Basis

LAR sets the quantitative standards: LCR (chapter 2), NSFR (chapter 3), NCCF (chapter 4), the operating cash flow statement for smaller banks (chapter 5) and monitoring tools including intraday. B-6 sets the qualitative principles: risk appetite, contingency funding plan, internal stress testing, collateral management and intraday liquidity management. Intraday tools follow BCBS 248 and are relevant to Lynx (Canada's high-value payment system) participants.

### Typical parameter ranges and internal targets

| Measure | Regulatory | Typical D-SIB | Plausible internal limit or target |
|---|---|---|---|
| LCR | 100% | 125-145% (quarterly average) | Board limit 110%; management target 120%; early warning 115% |
| NSFR | 100% | 112-120% | Limit 105%; target at least 110% |
| NCCF survival horizon | Supervisory judgement | More than 3 months | Internal minimum 90 days in combined stress; at least 30 days by currency |
| Intraday usage, peak / average | n/a | Peak usage about 5-15% of available intraday liquidity | Alert above 50% of available collateral pledged to Lynx |
| HQLA composition | L2 cap 40% | L1 about 80-90% | Internal L1 share at least 75% |

### Suggested Juniper Bay SOPs

- **LIQ-01 Daily LCR Production and Attestation.** Daily internal LCR and monthly OSFI filing, including the run-off category mapping table.
- **LIQ-02 NSFR Quarterly Calculation.** ASF/RSF mapping by product and the quarterly OSFI return.
- **LIQ-03 NCCF Survival Horizon Report.** Monthly NCCF by currency, with breach escalation to ALCO.
- **LIQ-04 Intraday Liquidity Monitoring (Lynx).** Real-time throughput, peak usage and time-critical payment tracking.

### Sources

- OSFI LAR 2026 backgrounder: https://www.osfi-bsif.gc.ca/en/news/backgrounder-final-liquidity-adequacy-requirements-guideline-2026
- OSFI LAR 2026 letter: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/liquidity-adequacy-requirements-guideline-2026-letter
- OSFI LAR 2027 draft chapter 4 (NCCF): https://www.osfi-bsif.gc.ca/sites/default/files/documents/2027-lar-nl-dft-ch-4-en.pdf
- OSFI NCCF change control log: https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns/filing-financial-returns/financial-reporting-instructions/net-cumulative-cash-flow-change-control-log
- OSFI pillar 2 liquidity discussion paper: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/draft-liquidity-adequacy-requirements-guideline-2026-discussion-paper-pillar-2-liquidity-funding
- BIS LCR (LCR30-40): https://www.bis.org/basel_framework/standard/LCR.htm
- BIS NSFR: https://www.bis.org/basel_framework/standard/NSF.htm
- BIS BCBS 248, intraday monitoring tools: https://www.bis.org/publ/bcbs248.htm

---

## 3. Interest rate risk in the banking book (IRRBB)

### Formula

```text
EVE        = Sum over t of CF_t x DF_t    (banking-book assets - liabilities, excluding equity; NMDs per behavioural profile)
Delta EVE(s) = EVE_shocked(s) - EVE_base
Delta NII(s) = NII_12m,shocked(s) - NII_12m,base      (constant balance sheet, 12-month horizon)
Outlier test: max over the six scenarios of (- Delta EVE) > 15% of Tier 1 capital -> supervisory outlier

Standard shocks (BCBS, currency-specific; CAD: parallel 200 bps, short 300 bps, long 150 bps   [verify CAD calibration]):
  Short shock at tenor t:  S_short(t) = S_short x e^(-t/4)
  Long shock at tenor t:   S_long(t)  = S_long x (1 - e^(-t/4))
  1 Parallel up / 2 Parallel down: +/- S_parallel
  3 Steepener: -0.65 x |S_short(t)| + 0.9 x |S_long(t)|
  4 Flattener: +0.8 x |S_short(t)| - 0.6 x |S_long(t)|
  5 Short up / 6 Short down: +/- S_short(t)
Post-shock rate floor: -150 bps at overnight, rising by 3 bps per year of tenor to 0 at 50 years (or a bank floor)

Prepayment:
  SMM = 1 - (1 - CPR)^(1/12)
  Prepayment_m = SMM x (Balance_(m-1) - Scheduled principal_m)
  CPR = f(refinance incentive, seasoning, month of year, penalty structure, renewal timing)

NMD core and non-core split:
  Core balance = stable portion (statistical, e.g. the minimum of balances over a lookback, or a volatility-based floor)
  Pass-through (deposit beta) determines repricing; core is slotted into tenor buckets up to the cap
```

### Variables

- `CF_t` is the cash flow at time t.
- `DF_t` is the discount factor on a risk-free curve (CORRA OIS for CAD, SOFR for USD), with or without commercial margins (consistently applied).
- NMD means non-maturity deposits.
- CPR is the conditional (annualized) prepayment rate and SMM the single monthly mortality.

### Conventions

- **BCBS caps on NMD core** (B-12 follows BCBS 368):
  - Retail transactional: core at most 90%, average maturity at most 5 years.
  - Retail non-transactional: core at most 70%, at most 4.5 years.
  - Wholesale: core at most 50%, at most 4 years.
- **Canadian mortgage specifics.**
  - The dominant product is a 5-year fixed-rate term within a 25-year amortization.
  - Prepayment privileges allow 10-20% of principal a year without penalty.
  - Prepayment penalties are 3 months' interest or the interest rate differential (IRD), which suppresses rate-driven refinancing.
  - Renewal behaviour, including early renewal up to 120 days before term, matters as much as prepayment.
  - Mortgage commitments (rate holds of 90-120 days) carry pipeline risk.
- **Hedging and reporting.**
  - Equity is excluded from EVE, but banks often run an "equity duration" target (for example a 2-5 year modelled tenor for equity investment).
  - Both NII and EVE are reported monthly to ALCO.
  - Sensitivity is also commonly reported as +/-100 bps parallel NII and EVE, which is what Canadian banks disclose in their MD&A.

### Basis

B-12 sets the expectations for IRRBB governance, measurement and limits. It requires both economic value and earnings measures, the standard shock scenarios, documented behavioural assumptions with validation, and Pillar 3 disclosure, all aligned with the BCBS IRRBB standards.

### Typical parameter ranges and internal targets

| Parameter | Typical range |
|---|---|
| Mortgage CPR (Canadian residential) | 8-15% a year (lower in rising-rate periods, higher in falling) |
| HELOC paydown | 15-25% a year |
| Core share of retail chequing | 70-90%; replicating tenor 3-5 years |
| Core share of high-interest savings | 40-60%; tenor 1-2 years |
| Deposit beta (savings) | 0.2-0.5 |
| +100 bps parallel impact on 12-month NII | +1% to +3% of NII (asset-sensitive) |
| +100 bps parallel impact on EVE | -2% to -5% of common equity |
| Internal EVE limit | Worst of six scenarios at most 10% of Tier 1 (management trigger 8%) |
| Internal NII limit | Worst 12-month NII decline at most 5% of forecast NII |

### Suggested Juniper Bay SOPs

- **IRR-01 Monthly EVE and NII Sensitivity Run.** Six standard shocks plus ±100 bps, with outlier test and ALCO pack.
- **IRR-02 Mortgage Prepayment and Renewal Model Calibration.** Annual CPR and SMM recalibration and monthly backtesting.
- **IRR-03 Non-Maturity Deposit Behavioural Assumption Review.** Core/non-core split, beta and tenor; annual validation under E-23.

### Sources

- OSFI Guideline B-12: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/interest-rate-risk-management
- BIS BCBS 368, IRRBB standards: https://www.bis.org/bcbs/publ/d368.htm
- BIS SRP31 (IRRBB) shock parameters: https://www.bis.org/basel_framework/chapter/SRP/31.htm

---

## 4. Funds transfer pricing (FTP)

### Formula

```text
FTP rate (asset or liability) = Base rate(matched tenor or repricing) + Liquidity premium(behavioural tenor)
                                + Contingent liquidity charge + Option cost (prepayment or commitment) + Other adjustments

Base rate:       CAD = CORRA OIS swap curve (after the CDOR cessation on June 28, 2024); USD = SOFR curve
Liquidity premium(t) = Bank's marginal term funding spread over OIS at tenor t
                       (for example senior unsecured or deposit-note spread curve, blended with covered bond and deposit funding mix)
Contingent liquidity charge (CLC) = HQLA buffer required by the product x (cost of carrying HQLA)
                                    = LCR run-off rate x (Funding cost - HQLA yield) [per unit of balance]
Liquidity credit for deposits = Liquidity premium(behavioural tenor) x (1 - run-off rate)

Matched-maturity FTP spread (asset)  = Customer rate - FTP rate
Deposit FTP credit (replicating portfolio):
  FTP_NMD = Sum over k of w_k x MovingAverage(Swap rate at tenor k over k months), with Sum w_k = 1
  (for example 30% overnight, 20% 1y ladder, 30% 3y ladder, 20% 5y ladder)
```

### Variables

- `w_k` is the replicating weight for tranche k.
- Ladder: each tranche rolls 1/k of its balance each month at the then-current rate. This produces a stable margin over time.

### Conventions

- **Pricing basis.**
  - Matched-maturity FTP is locked at origination for fixed-rate products and reset at repricing for floating.
  - The behavioural tenor (from IRRBB models) drives the liquidity premium on NMDs and the amortizing profile on mortgages.
  - Mortgages use a cash-flow-weighted FTP across the amortization within the 5-year term.
- **Liquidity charges and credits.**
  - Undrawn commitments attract a CLC based on the LCR CCF.
  - Insured mortgages that are funded through NHA MBS or the CMB programme get a lower liquidity premium (securitization funding cost).
- **Governance.**
  - Treasury owns the FTP curve, publishes it daily and submits it to ALCO.
  - FTP results feed segment NIM and RAROC.

### Basis

There is no OSFI FTP-specific guideline. B-6 expects liquidity costs, benefits and risks to be incorporated into internal pricing, performance measurement and new product approval, consistent with BCBS liquidity principles (Principle 4). B-12 expects interest rate risk to be transferred to Treasury.

### Typical parameter ranges and internal targets

| Parameter | Typical value |
|---|---|
| CAD liquidity premium | 1y 15-35 bps, 3y 50-80 bps, 5y 70-110 bps, 10y 100-150 bps over CORRA OIS |
| CLC on undrawn corporate revolvers | 5-20 bps a year on the undrawn amount |
| Liquidity credit on stable retail deposits | 40-80 bps |
| Liquidity credit on wholesale non-operational deposits | 0-10 bps |
| Replicating portfolio mix for chequing | 60-80% placed in 3-5 year ladders |
| Replicating portfolio mix for high-interest savings | 60-80% overnight to 1 year |

### Suggested Juniper Bay SOPs

- **FTP-01 Daily FTP Curve Construction.** Building the CORRA OIS base curve plus the term liquidity premium curve, with ALCO approval.
- **FTP-02 Product FTP Assignment and Behavioural Tenor Mapping.** Mapping each product to its FTP method (matched, replicating or pooled).
- **FTP-03 Contingent Liquidity Charge Calibration.** Annual recalibration of CLC to LCR run-offs and HQLA carry cost.
- **FTP-04 Non-Maturity Deposit Replicating Portfolio Rebalancing.** Quarterly review of tranche weights and backtesting of margin stability.

### Sources

- OSFI Guideline B-6, Liquidity Principles: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/liquidity-principles
- BIS, Principles for Sound Liquidity Risk Management (Principle 4): https://www.bis.org/publ/bcbs144.htm
- Bank of Canada, CORRA and CDOR transition: https://www.bankofcanada.ca/rates/interest-rates/corra/

---

## 5. Credit risk

### Formula

```text
IFRS 9 ECL:
  Stage 1: ECL = Sum over t = 1..12 months of PD_t (marginal) x LGD_t x EAD_t x DF_t
  Stage 2: ECL = Sum over t = 1..lifetime of marginal PD_t x LGD_t x EAD_t x DF_t
  Stage 3: ECL = EAD x LGD (PD = 100%), or individually assessed DCF shortfall
  Probability-weighted ECL = Sum over s of w_s x ECL_s      (scenarios s = base, upside, downside, severe downside)
  Final ACL = Modelled ECL + Management overlays (post-model adjustments) +/- expert credit judgement
  DF_t uses the effective interest rate

EAD = Drawn + CCF x Undrawn   (IFRS 9 uses behavioural lifetime for revolvers; regulatory CCF for capital)
Regulatory expected loss EL = PD x LGD x EAD
Point-in-time PD (IFRS 9) = f(TTC PD, macro variables)  e.g. Vasicek Z-factor: PD_PIT = N( (G(PD_TTC) - sqrt(rho) x Z) / sqrt(1-rho) )

Concentration:
  Single-name exposure / Tier 1 capital
  Sector HHI = Sum over i of (Exposure_i / Total)^2
  Large exposure ratio = Exposure to counterparty or connected group (after CRM) / Tier 1 capital
```

### Variables

- **PD**: from the rating master scale.
- **LGD**: point-in-time and forward-looking for IFRS 9; downturn for capital.
- **CCF**: credit conversion factor.
- **w_s**: scenario weight.
- **Z**: systematic credit index.
- **SICR**: significant increase in credit risk.

### Conventions

- **Staging (SICR triggers).** Banks use any of the following:
  - a relative increase in lifetime PD since origination above a threshold (for example 2-3x and an absolute increase of more than 50-100 bps for retail)
  - a downgrade of 3 or more notches on a 22-notch scale (or 1-2 notches from investment grade into the high-yield or watch range)
  - placement on the watchlist or special accounts
  - forbearance
  - the 30 days past due backstop
- Stage 3 means credit-impaired (default). Default is 90 days past due (OSFI also treats it as unlikeliness to pay), and for credit cards 180 days.
- **Scenarios.** Four macro scenarios are common in Canada: base, upside, downside and severe downside. Variables include:
  - GDP
  - unemployment
  - house price index
  - CORRA or the BoC overnight rate
  - the 5-year GoC yield
  - oil price (WCS/WTI)
  - BBB spreads
  - the S&P/TSX
  - US GDP and unemployment
  - The horizon is 3-5 years of explicit forecast before reverting to long-run averages.
- **Overlays.** Typical overlays cover tariff and trade uncertainty, mortgage renewal payment shock and sector concentrations. They require documented quantification, approval at a committee such as an ACL Committee, and release triggers.
- **Rating scales.**
  - Wholesale uses a 22-notch borrower risk rating (BRR) mapped to agency equivalents: 1-10 investment grade, 11-19 non-investment grade, 20-22 default or impaired. Alternatively a 1-10 scale with +/- modifiers.
  - The PD master scale is set at the band midpoint, geometric between band boundaries. For example AAA 0.03% (floored at 0.05% for capital), A 0.06-0.10%, BBB 0.15-0.40%, BB 0.6-2%, B 3-8%, CCC 15-30%, default 100%.
  - Retail uses pooled PD segments (behaviour score, delinquency, LTV).
- **Large exposures.**
  - The OSFI D-SIB limit is 25% of Tier 1 capital per counterparty or connected group.
  - It is 15% for exposures between D-SIBs and G-SIBs, and D-SIB to D-SIB **[verify]**.
  - Exposures of 10% of Tier 1 or more are reportable.
  - Sovereign and central bank exposures are exempt.

### Basis

OSFI's IFRS 9 guideline sets the ECL expectations for D-SIBs, building on the BCBS guidance on credit risk and accounting for expected credit losses. CAR chapters 4 and 5 cover capital PD, LGD and EAD and IRB minimum requirements (rating system design, quantification, validation). B-2 covers large exposure limits. B-20 and B-21 cover mortgage underwriting and insurance. E-23 covers model risk for PD, LGD and EAD models.

### Typical parameter ranges and internal targets

| Parameter | Typical range |
|---|---|
| Scenario weights | Base 50-60%; upside 10-15%; downside 20-30%; severe downside 5-10% |
| Stage mix by balance | Stage 1 about 85-90%, Stage 2 about 8-14%, Stage 3 about 0.5-1% |
| Overlays | 5-15% of performing ACL in uncertain periods |
| Retail CCF, credit card undrawn | 50-80% |
| Retail CCF, HELOC | 30-60% |
| Wholesale revolvers | 40-75% |
| Single-name limits | Investment grade at most CAD 1.5-2.5B (about 2-4% of Tier 1) and non-investment grade at most CAD 0.5-1B, scaled by BRR; internal soft limit at 10% of Tier 1 |
| Sector limits | At most 10% of the wholesale book for any single sector; for example CRE at most 12%, oil and gas at most 5% |

### Suggested Juniper Bay SOPs

- **CRD-01 IFRS 9 ECL Quarterly Run and Staging.** SICR assessment, scenario weighting, ACL Committee sign-off.
- **CRD-02 Management Overlay Governance.** Quantification, approval, monitoring and release of post-model adjustments.
- **CRD-03 Borrower Risk Rating and PD Master Scale Maintenance.** The 22-notch BRR assignment, override process and annual master-scale recalibration.
- **CRD-04 Large Exposure and Concentration Limit Monitoring.** Daily connected-group aggregation against B-2 and internal sector limits.

### Sources

- OSFI IFRS 9 guideline: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/ifrs-9-financial-instruments-disclosures
- OSFI Guideline B-2, Large Exposure Limits: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/large-exposure-limits-domestic-systemically-important-banks
- BIS, Guidance on credit risk and accounting for ECL: https://www.bis.org/bcbs/publ/d350.htm
- BIS large exposures (LEX): https://www.bis.org/basel_framework/standard/LEX.htm
- OSFI CAR 2027 chapter 5 (IRB): https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2027-chapter-5-credit-risk-internal-ratings-based-approach

---

## 6. Market risk and counterparty credit risk

### Formula

```text
Historical-simulation VaR (99%, 1-day):
  P&L_i = Revaluation of the current portfolio under the risk-factor changes of historical day i (lookback of 250-500 days)
  VaR_99 = -(3rd-worst P&L out of 250, or interpolated 1st percentile)
Stressed VaR: same calculation using a 250-day window from a stressed period (for example 2008-09)

FRTB IMA expected shortfall (97.5%):
  ES_T = sqrt( (ES_T(P))^2 + Sum over j >= 2 of ( ES_T(P, j) x sqrt( (LH_j - LH_(j-1)) / T ) )^2 ),  T = 10 days
  Liquidity horizons LH: 10, 20, 40, 60, 120 days
  IMCC = rho x ES_unconstrained + (1 - rho) x Sum ES_risk-class,  rho = 0.5
  Capital (IMA) = max( IMCC_(t-1) + SES_(t-1) ; m_c x IMCC_avg60 + SES_avg60 ) + DRC
                  m_c = 1.5 + backtesting add-on (0 to 0.5)
FRTB SA = Sensitivities-based method (delta + vega + curvature, aggregated across 3 correlation scenarios) + DRC + RRAO

Backtesting traffic light (250 days, 99% VaR):
  Green 0-4 exceptions | Amber 5-9 | Red 10+
  FRTB desk level: exceptions at both 99% and 97.5%; a desk fails above 12 (99%) or 30 (97.5%)
  P&L attribution test: Spearman correlation and KS test between HPL and RTPL (green, amber or red zones)

SA-CCR:
  EAD = alpha x (RC + PFE),  alpha = 1.4
  RC (unmargined) = max(V - C, 0);   RC (margined) = max(V - C, TH + MTA - NICA, 0)
  PFE = multiplier x AddOn_aggregate
  multiplier = min{ 1 ; 0.05 + 0.95 x exp( (V - C) / (2 x 0.95 x AddOn_aggregate) ) }
  Trade add-on = SF x delta x d x MF;   MF_unmargined = sqrt(min(M,1 year)/1 year);  MF_margined = 1.5 x sqrt(MPOR/1 year)

CVA:
  BA-CVA (reduced) K_reduced = sqrt( (rho x Sum_c SCVA_c)^2 + (1 - rho^2) x Sum_c SCVA_c^2 ),  rho = 0.5
                   SCVA_c = (1/alpha) x RW_c x Sum over netting sets of (M_NS x EAD_NS x DF_NS),  alpha = 1.4
                   K = DS x K_reduced,  DS = 0.65 (full version blends in hedges: beta = 0.25)
  SA-CVA: sensitivities to counterparty credit spread and exposure risk factors, m_CVA = 1 (supervisor may raise)
```

### Variables

- **SES**: stressed expected shortfall for non-modellable risk factors.
- **DRC**: default risk charge.
- **RRAO**: residual risk add-on.
- **HPL / RTPL**: hypothetical P&L and risk-theoretical P&L.
- **V / C**: mark-to-market value and collateral.
- **SF**: supervisory factor.
- **d**: adjusted notional.
- **TH / MTA / NICA**: threshold, minimum transfer amount and net independent collateral amount.

### Conventions

- **Supervisory factors** for SA-CCR:

  | Asset class | Supervisory factor |
  |---|---|
  | Interest rate | 0.5% |
  | FX | 4% |
  | Credit single name | 0.38% (AAA/AA) to 6% (CCC), by rating |
  | Credit index | 0.38% (IG) / 1.06% (SG) |
  | Equity | 32% single name / 20% index |
  | Commodity | Electricity 40%; others 18% |

- **MPOR**: at least 10 business days for OTC with margin, and 5 days for SFTs.
- **Effective dates and approach.**
  - FRTB and the revised CVA took effect for D-SIBs from fiscal Q1 2024 (November 2023 for October year-ends).
  - Internal VaR and SVaR are still used for internal risk limits even where capital is FRTB-based.
  - Many D-SIBs use FRTB SA for a significant share of desks.

### Basis

CAR chapter 9 covers market risk under FRTB: the boundary, SA, IMA, desk approval, P&L attribution and backtesting. Chapter 8 covers CVA (BA-CVA and SA-CVA; a de minimis option is not relevant to D-SIBs). Chapter 7 covers counterparty credit risk (SA-CCR and the IMM if approved), plus exposures to CCPs.

### Typical parameter ranges and internal targets

| Parameter | Typical value |
|---|---|
| Average trading VaR (99%, 1-day) for a large Canadian bank | CAD 30-60M |
| Stressed VaR | 2-3x VaR |
| Firm VaR limit | About CAD 80-100M; desk VaR limits sum to more than firm (diversification) |
| Market risk RWA | 3-6% of total RWA |
| CVA RWA | 1-3% of total RWA |
| CCR RWA | 3-5% of total RWA |
| Backtesting | Expect 0-3 exceptions a year at firm level; amber triggers model review |

### Suggested Juniper Bay SOPs

- **MKT-01 Daily VaR, SVaR and ES Production.** Historical simulation runs, limit monitoring and breach escalation.
- **MKT-02 Backtesting and P&L Attribution.** Daily exceptions log, quarterly traffic-light summary and FRTB desk eligibility.
- **MKT-03 SA-CCR EAD Calculation.** Netting set and hedging set construction, collateral and margin inputs, alpha 1.4.
- **MKT-04 CVA Capital Calculation (BA-CVA / SA-CVA).** Monthly CVA capital and eligible hedge recognition.

### Sources

- OSFI CAR 2027 chapter 9, market risk: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2027-chapter-9-market-risk
- OSFI CAR 2027 chapter 8, CVA: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2027-chapter-8-credit-valuation-adjustment-cva-risk
- BIS MAR33 (IMA): https://www.bis.org/basel_framework/chapter/MAR/33.htm
- BIS CRE52 (SA-CCR): https://www.bis.org/basel_framework/chapter/CRE/52.htm
- BIS MAR50 (CVA): https://www.bis.org/basel_framework/chapter/MAR/50.htm
- BIS, Supervisory framework for backtesting (1996): https://www.bis.org/publ/bcbsc223.pdf

---

## 7. Operational risk

### Formula

```text
Business Indicator (BI) = ILDC + SC + FC     (3-year averages)
  ILDC = min( |Interest income - Interest expense| ; 2.25% x Interest-earning assets ) + Dividend income
  SC   = max(Other operating income ; Other operating expense) + max(Fee income ; Fee expense)
  FC   = |Net P&L trading book| + |Net P&L banking book|

BIC (Canadian thresholds per CAR chapter 3):
  12% x BI up to CAD 1.5B
  + 15% x (BI between CAD 1.5B and 45B)
  + 18% x (BI above CAD 45B)

Loss Component LC = 15 x average annual net operational risk losses over 10 years
ILM = ln( e - 1 + (LC / BIC)^0.8 )
Operational risk capital ORC = BIC x ILM ;  Operational RWA = 12.5 x ORC

RCSA inherent / residual risk score = Likelihood (1-5) x Impact (1-5) -> 1-25 heat map
  Residual = Inherent x control effectiveness adjustment (for example Effective 0.4 / Partially 0.7 / Ineffective 1.0)
  Ratings: 1-4 Low (green), 5-9 Moderate (yellow), 10-16 High (amber), 20-25 Critical (red)
KRI status: Green < amber threshold <= Amber < red threshold <= Red
```

### Variables

- **ILDC**: interest, leases and dividend component.
- **SC**: services component.
- **FC**: financial component.
- **ILM**: internal loss multiplier.

### Conventions

- **Canadian choice on ILM.** OSFI uses a calculated ILM (the national discretion to set ILM = 1 was not taken for D-SIBs).
  - D-SIBs must use the standardized approach with 10 years of high-quality loss data, so ILM can be below 1 for banks with low historical losses.
  - Banks without 10 years of qualifying data use ILM of at least 1.
- **Loss data.** The collection threshold is CAD 30,000 net loss for the capital calculation. Banks collect internally from a lower threshold, often CAD 10,000 or CAD 0 for some event types. Losses are grouped by Basel event type (7 Level-1 categories) and business line.
- **Exclusions.** A loss can be excluded only with OSFI approval, if it exceeds 5% of average annual losses and has been in the database for at least 3 years.
- **Impact scale.** RCSA impact is assessed on financial, regulatory, reputational, customer and operational resilience dimensions, using the worst dimension.

### Basis

CAR chapter 3 sets operational risk capital: BI, BIC, ILM, loss data standards and simplified approaches for smaller banks. E-21 sets operational risk management and resilience expectations: governance, taxonomy, RCSA, KRIs, scenario analysis, incident management, critical operations and impact tolerances. B-13 and B-10 cover technology, cyber and third-party risk.

### Typical parameter ranges and internal targets

| Parameter | Typical value |
|---|---|
| BI for a large D-SIB | CAD 30-50B; BIC about CAD 5-7B |
| ILM | 0.8-1.1 |
| Operational RWA | 9-13% of total RWA |
| KRI: critical system unplanned downtime | Amber more than 2 hours a month, Red more than 4 hours |
| KRI: overdue audit issues | Amber 5+, Red 10+ |
| KRI: staff turnover in critical roles | Amber 12%, Red 18% |
| KRI: phishing click rate | Amber 3%, Red 5% |
| KRI: failed trades | Amber 0.5%, Red 1% |

### Suggested Juniper Bay SOPs

- **OPR-01 Operational Risk Capital (BIC and ILM) Calculation.** Annual BI build from financial statements and quarterly loss component refresh.
- **OPR-02 Operational Loss Event Capture and Validation.** Thresholds, event type mapping, recoveries and the timing-loss process.
- **OPR-03 RCSA Execution and Heat Map Scoring.** Annual RCSA cycle with the 5x5 likelihood and impact scale and control testing.
- **OPR-04 KRI Threshold Setting and Breach Escalation.** Calibration and governance of amber and red thresholds.

### Sources

- OSFI CAR 2027 chapter 3, operational risk: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/capital-adequacy-requirements-car-2027-chapter-3-operational-risk
- OSFI Guideline E-21: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/operational-risk-management-resilience-guideline
- BIS OPE25 (standardized approach): https://www.bis.org/basel_framework/chapter/OPE/25.htm

---

## 8. Stress testing and capital planning

### Formula

```text
Stressed CET1 ratio_t = (CET1_0 + Sum of stressed net income - Dividends - Buybacks +/- OCI and other changes)
                        / Stressed RWA_t
Peak-to-trough drawdown = CET1 ratio_0 - min over t of CET1 ratio_t (in bps)
Stressed PCL_t = Sum over segments of ECL_stressed (with scenario PD and LGD) - ECL_prior

Capital generation (organic, per period, bps of RWA):
  Delta CET1 ratio = (Net income to common - Common dividends) / RWA_avg
                     - CET1 ratio_0 x (RWA growth / RWA_end)  +/- other (OCI, deductions, FX)
Internal capital generation rate = ROE x (1 - payout ratio)
Payout ratio = Dividends per common share / EPS   (or total distributions including buybacks / net income)
Capital headroom = (CET1 ratio - target) x RWA
Buyback capacity = CET1 surplus over (target + stress drawdown + buffer)

Reverse stress test: solve for the scenario severity s* such that CET1 ratio(s*) = point of non-viability or the Pillar 1 + CCB floor,
  or the LCR falls below 100%, or TLAC is breached
```

### Conventions

- **Scenario set.**
  - ICAAP uses a 3-5 year horizon with base, adverse and severely adverse scenarios.
  - The severe scenario is typically a Canadian housing correction (house prices -30% to -40%), unemployment peaking at 10-12%, GDP falling 4-6% peak to trough, and a commodity price shock.
  - Scenario parameters for OSFI's supervisory exercises are set by OSFI, with the Bank of Canada running a separate macro-financial system stress test.
  - The bank also runs idiosyncratic scenarios (cyber, conduct, funding).
- **Management actions.** Credit for management actions is shown separately, before and after.
- **Payout and capital generation.** The dividend payout target is typically 40-50% of adjusted earnings. Capital generation is typically 25-40 bps of CET1 a quarter before RWA growth.

### Basis

- **E-19 (ICAAP):** requires a board-owned internal capital assessment covering all material risks, including those not in Pillar 1 (IRRBB, concentration, pension, strategic, climate). It sets internal capital targets above regulatory minimums, links them to strategy, and requires annual submission to OSFI.
- **E-18 (Stress Testing):** sets programme expectations: severe but plausible scenarios, reverse stress testing, and use in limits and planning.
- **OSFI enterprise-wide or supervisory stress test (EBT):** the term commonly used for OSFI's supervisor-led exercise, in which D-SIBs project results under OSFI scenarios **[verify the exact name and frequency]**.
- **B-15:** adds climate scenario analysis (the Standardized Climate Scenario Exercise).

### Typical parameter ranges and internal targets

| Parameter | Typical value |
|---|---|
| Severe-scenario CET1 drawdown | 150-300 bps |
| Post-stress CET1 floor in risk appetite | At least 9.0-9.5% (above the 8.0% target before the DSB, which is intended to be usable in stress) |
| Dividend payout | 40-50% |
| Buyback | Opportunistic: normal-course issuer bid (NCIB) of 1-3% of shares |

### Suggested Juniper Bay SOPs

- **STR-01 Annual ICAAP Preparation and Submission.** Risk inventory, internal capital targets, board approval, OSFI filing.
- **STR-02 Enterprise Stress Test Execution.** Scenario translation to PD, LGD, NII and RWA, aggregation, and challenge.
- **STR-03 Reverse Stress Testing.** Annual identification of breaking-point scenarios for capital, liquidity and TLAC.
- **STR-04 Capital Plan and Distribution Recommendation.** Quarterly dividend, NCIB and issuance decisions against headroom.

### Sources

- OSFI Guideline E-19, ICAAP: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/internal-capital-adequacy-assessment-process-icaap-deposit-taking-institutions
- OSFI Guideline E-18, Stress Testing: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/stress-testing-guideline-e-18
- Bank of Canada, Financial System Review / stress testing: https://www.bankofcanada.ca/publications/fsr/
- OSFI Guideline B-15, Climate Risk Management: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/climate-risk-management

---

## 9. Performance and profitability

### Formula

```text
RAROC = (Revenue - Expenses - Expected loss - Taxes + Capital benefit) / Economic capital
        Capital benefit = Economic capital x risk-free (or funding) rate
Economic capital = Unexpected loss at 99.9% (or a target rating confidence of 99.95%) for credit + market + operational + business
                   risk - diversification
Segment ROE (return on allocated common equity) = Segment net income to common / Allocated common equity
  Allocated equity = (Segment RWA x CET1 target ratio) + Segment goodwill and intangibles (or max of regulatory and EC)
Efficiency ratio = Non-interest expenses / Total revenue (TEB, net of insurance claims)
Operating leverage = Revenue growth % - Expense growth %
NIM = Net interest income / Average earning assets (or average total assets)
PCL ratio = PCL (annualized) / Average net loans and acceptances   (bps; also shown for impaired loans only)
Provision coverage = ACL / Gross impaired loans; ACL ratio = ACL / Gross loans
GIL ratio = Gross impaired loans / Gross loans and acceptances
EPS (basic) = (Net income - Preferred dividends - LRCN/AT1 distributions) / Weighted average common shares
EPS (diluted) adds dilutive options
Adjusted EPS excludes specified items (amortization of acquired intangibles, integration costs)
Dividend payout ratio = Common dividends / Net income to common
ROTCE = Net income to common (adjusted for intangible amortization) / Average tangible common equity
```

### Conventions

- Revenue on a taxable-equivalent basis (TEB) uplifts tax-exempt dividend income.
- Canadian D-SIBs report "adjusted" (non-GAAP) and "reported" measures side by side.
- Segments are typically:
  - Canadian Personal and Commercial Banking
  - Wealth Management
  - Capital Markets
  - US or International Banking
  - Corporate Support (Treasury and FTP residual)
- Capital allocation is done at the CET1 target ratio (11.5-12% of RWA) plus intangibles.

### Basis

These measures are not regulated, apart from disclosure under Canadian securities rules (National Instrument 52-112 on non-GAAP measures). Economic capital models are subject to E-23 and are part of the ICAAP under E-19.

### Typical parameter ranges and internal targets

| Measure | Typical 2025-26 range |
|---|---|
| ROE (adjusted, enterprise) | 12-16%; medium-term target 15%+ |
| Segment ROE, P&C | 20-30% |
| Segment ROE, Capital Markets | 10-15% |
| Efficiency ratio | 52-60%; target in the low 50s |
| All-bank NIM | 1.6-2.3% |
| Canadian P&C NIM | 2.6-2.9% |
| PCL ratio, total | 35-55 bps (elevated, from tariff and unemployment pressure) |
| PCL ratio, impaired | 25-45 bps |
| ACL coverage of GIL | 60-90%; total ACL about 0.6-0.8% of loans |
| Dividend payout | 40-50% |
| RAROC hurdle | Cost of equity about 9.5-11% |

### Suggested Juniper Bay SOPs

- **PRF-01 Segment Capital Allocation and ROE Reporting.** Quarterly attribution of RWA, capital and intangibles to segments.
- **PRF-02 RAROC Pricing for Wholesale Credit.** Deal-level RAROC calculator inputs (PD, LGD, EC, FTP) and the hurdle test.
- **PRF-03 Non-GAAP Adjusted Measures Reconciliation.** Defining specified items and reconciling them to IFRS results for MD&A.

### Sources

- CSA National Instrument 52-112: https://www.osc.ca/en/securities-law/instruments-rules-policies/5/52-112
- BIS, Range of practices in economic capital: https://www.bis.org/publ/bcbs152.htm
- Bank Pillar 3 and supplementary financial information reports, for example https://www.rbc.com/investor-relations/ and https://www.td.com/ca/en/about-td/for-investors/investor-relations (reference ranges only)

---

## 10. Treasury

### Formula

```text
Hedge effectiveness (IFRS 9 hedge accounting, or IAS 39 macro hedges retained by most Canadian banks):
  Dollar-offset ratio = Cumulative change in fair value of the hedging instrument / Cumulative change in fair value of the hedged item (hypothetical derivative)
                        accepted range 80%-125% (IAS 39 bright line; IFRS 9 requires an "economic relationship" plus a hedge ratio)
  Regression: Delta FV_hedge = alpha + beta x Delta FV_item + e ; effective if R^2 >= 0.80, beta in [-1.25, -0.80], significant F-test
  Ineffectiveness to P&L = over- or under-hedge in fair value hedges, and the lesser-of test in cash flow hedges

Covered bonds (CMHC Canadian Registered Covered Bond Programs Guide):
  OC ratio = (Value of the cover pool / Principal of covered bonds outstanding) - 1
  Asset Coverage Test: Adjusted Aggregate Asset Amount >= Covered bonds outstanding (CAD equivalent)
    Adjusted Aggregate Asset Amount = min( Sum of LTV-adjusted true balance ; Asset Percentage x Sum of balances ) + cash + substitute assets - deductions
    Asset Percentage (AP) is usually 90-97%, meaning OC of about 3-11%
  Valuation Calculation and Amortization Test (after issuer default)
  Indexed property valuation, at least quarterly; LTV cap of 80% for credit in the cover pool
  Covered bond issuance limit: covered bond collateral at most 5.5% of total on-balance sheet assets (OSFI limit) [verify current %]

Securitization (insured mortgages):
  NHA MBS: pool of CMHC- or privately insured mortgages; CMHC timely-payment guarantee; guarantee fee by tenor
  Canada Mortgage Bond (CMB): the Canada Housing Trust buys NHA MBS and issues bullet CMBs; swaps the MBS amortizing cash flows to bullet
  Securitization funding cost = GoC yield + CMB spread + guarantee fee + swap cost
  Accounting: mortgages are generally NOT derecognized (the bank retains prepayment and reinvestment risk); stays on balance sheet with secured liability

Deposit beta:
  beta = Delta deposit rate / Delta policy rate (BoC overnight), measured over a rate cycle; can be asymmetric (up and down)
  Cumulative beta_T = (r_dep,T - r_dep,0) / (r_policy,T - r_policy,0)
  Lagged regression: Delta r_dep,t = Sum over k of beta_k x Delta r_policy,(t-k) + e
```

### Conventions

- Hedge accounting applies to fair-value hedges of fixed-rate securities and deposit notes, cash-flow hedges of floating-rate loans, and net investment hedges of US operations.
- Canadian banks have largely retained IAS 39 for hedge accounting (an option IFRS 9 allows).
- Effectiveness is assessed prospectively and retrospectively, at least quarterly.
- Covered bond programmes must be CMHC-registered and are for uninsured residential mortgages only.
- CMB issuance is allocated by CMHC.

### Basis

- **IAS 39 / IFRS 9 hedge accounting:** sets hedge accounting rules (IFRS, not OSFI).
- **National Housing Act Part I.1 and CMHC Guide:** govern covered bonds.
- **OSFI:** sets a covered bond limit as a share of total assets, set out in an OSFI letter and policy; the assets count as encumbered for LAR.
- **CMHC:** runs the NHA MBS and CMB programmes, with guarantee fees and allocations. The CMB annual limit was raised to CAD 60B in 2023 **[verify for 2026]**.
- **Disclosure:** IFRS 7 governs disclosure.

### Typical parameter ranges and internal targets

| Parameter | Typical value |
|---|---|
| Dollar-offset (well-designed hedges) | 90-110% |
| Covered bond OC | Legislated minimum 3%; actual 5-15% |
| Asset percentage | 93-95% |
| Covered bonds outstanding | 3-5% of total assets |
| NHA MBS / CMB funding | 5-10% of total mortgages |
| Deposit beta, chequing | 0-0.1 |
| Deposit beta, savings | 0.2-0.4 |
| Deposit beta, high-interest savings | 0.5-0.8 |
| Deposit beta, term or GIC | 0.8-1.0 |
| Deposit beta, wholesale | About 1.0 |
| Through-the-cycle total deposit beta | About 0.4-0.55 |

### Suggested Juniper Bay SOPs

- **TRS-01 Hedge Accounting Designation and Effectiveness Testing.** Documentation, quarterly dollar-offset and regression tests, ineffectiveness booking.
- **TRS-02 Covered Bond Asset Coverage Test and Cover Pool Monitoring.** Monthly ACT and indexed valuation, the CMHC investor report.
- **TRS-03 NHA MBS Pooling and CMB Participation.** Mortgage pool eligibility, issuance calendar, swap execution.
- **TRS-04 Deposit Beta Estimation and Pricing Committee Input.** Quarterly beta estimation by product feeding IRRBB and FTP.

### Sources

- CMHC Canadian Registered Covered Bond Programs Guide: https://www.cmhc-schl.gc.ca/professionals/project-funding-and-mortgage-financing/securitization/covered-bonds
- CMHC NHA MBS and CMB: https://www.cmhc-schl.gc.ca/professionals/project-funding-and-mortgage-financing/securitization
- IFRS 9 Financial Instruments (hedge accounting): https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/
- BIS, Bank deposit betas (BIS Quarterly Review discussions): https://www.bis.org/publ/qtrpdf/r_qt2309.htm

---

## Other relevant OSFI items

- **B-20 and LTI.**
  - The minimum qualifying rate for uninsured mortgages is the greater of the contract rate + 2% or the 5.25% floor **[verify floor in 2026]**.
  - Since 2025 OSFI applies a portfolio loan-to-income limit: each lender limits the share of new uninsured originations above 4.5x LTI, measured quarterly, with an institution-specific cap.
  - OSFI's first quarterly release of 2026 confirmed that LTI limits stay in place alongside B-20 debt-service expectations.
  - Since late 2024, straight-switch renewals at another lender no longer require requalification.
- **E-23** (final, effective May 1, 2027) brings in AI and ML models. JBFG would be in its transition year: model inventory, risk tiering and validation for PD, LGD, ECL, IRRBB, FTP and LCR behavioural models.

Sources:

- https://www.osfi-bsif.gc.ca/en/news/loan-income-limit
- https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027
- https://www.osfi-bsif.gc.ca/en/news/backgrounder-guideline-e-23-model-risk-management
- https://www.blakes.com/insights/osfi-releases-final-guideline-e-23-for-model-risk-management-and-ai-use-by-frfis/

---

## Uncertain or changed in 2025-2026

1. **DSB cut to 3.0%** (from 3.5%) effective **June 19, 2026**, and its range narrowed to 0-3%. This is the first change since June 2023; it was held at every review from December 2023 to December 2025. The next review is December 2026 and was not yet published at the time of research. JBFG's all-in CET1 expectation is now 11.0%, and TLAC is 24.5%.
2. **Output floor frozen at 67.5%.** It was delayed in July 2024, then paused indefinitely in February 2025. CAR 2027 (dated Sept 10, 2026) keeps 67.5% "until further notice", with at least two years' notice before any increase. The 70% and 72.5% steps never happened.
3. **CAR 2027** takes effect November 2026 or January 2027 (the fiscal-year dependent start). A CAR 2028 draft (including operational risk chapter 3) is open for consultation until about Feb 17, 2027. Its changes are not reviewed here.
4. **LAR 2026** has applied since May 1, 2026: partnership and brokered deposit sub-categories, a single retail structured-note category, the autocallable maturity rule, contingent funding obligations, and a simpler definition of rate-sensitive deposits. A LAR 2027 draft targets May 1, 2027. Exact OSFI run-off percentages for the Canadian sub-categories were **not verified**.
5. **TLAC 2027 draft** (consultation to Nov 9, 2026; effective May 1, 2027) mainly covers legal opinions for foreign-law instruments. The TLAC leverage minimum of 7.25% is from memory and **not re-verified**.
6. **E-23** final, effective May 1, 2027, now covers AI and ML models.
7. **B-20 and LTI.** The loan-to-income limit was confirmed as permanent in early 2026. The current MQR floor (5.25%) was not re-verified.
8. **CDOR ceased June 28, 2024.** CORRA is the CAD base curve for FTP, IRRBB discounting and hedges.
9. **Values marked [verify] from memory:**
   - CAD bounds of the SME firm-size adjustment (7.5-75M)
   - the large-FI AVC asset threshold
   - OSFI's residential mortgage LGD floor
   - the Canadian CAD IRRBB shock sizes
   - the LCR retail stable run-off (5% compared with 3%)
   - the NSFR derivative liability RSF factor
   - the covered bond 5.5% of assets limit
   - the CMB annual limit
   - the B-2 15% D-SIB to D-SIB and G-SIB limit
   - the exact name of OSFI's enterprise-wide stress test ("EBT")
