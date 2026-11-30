---
title: "Retail Application Scorecard and Credit Limit Assignment"
id: retail-application-scorecard
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Retail Credit Risk Strategy"
version: "3.1"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay scales and applies its points-based application scorecard, assigns decision bands, tests unsecured debt service, assigns credit limits and measures overrides."
systems: [pilot, bureau-gateway]
policies: [retail-credit-policy, model-risk-policy]
refers_to: [retail-application-scorecard-parameters, retail-credit-policy-limits-schedule]
related: [sop-card-application-decisioning, sop-card-limit-increase-consent, retail-retail-credit-risk-strategy-overview, credit-card-operating-guide, personal-loan-operating-guide]
---

# Retail Application Scorecard and Credit Limit Assignment

## Purpose and scope

This methodology describes how Pilot turns an application for an unsecured retail credit product into a score, a decision band and a credit limit. It covers the points-based application scorecard, the scaling that gives points a fixed meaning in odds, the decision bands, the unsecured debt service test, the limit assignment matrix and the override measures. It applies to credit cards, personal loans, personal lines of credit and overdraft limits. Retail Credit Underwriting, the Head of Retail Credit Risk Strategy, model validators and the branch and digital teams rely on it.

## Formula

```text
Step 1  Log-odds of a good account   L = β0 + sum over characteristics i of ( β_i × WoE_i )
Step 2  Scaling                      Factor = PDO / ln(2);  Offset = TargetScore − Factor × ln(TargetOdds)
Step 3  Score                        Score = Offset + Factor × L
Step 4  Points per characteristic    Points_i = ( β_i × WoE_i + β0 / k ) × Factor + Offset / k       (k = number of characteristics)
Step 5  Odds and probability         Odds = exp((Score − Offset) / Factor);  PD = 1 / (1 + Odds)
Step 6  Decision band                Approve if Score ≥ Cut_approve; Refer if Cut_decline ≤ Score < Cut_approve; Decline otherwise
Step 7  Unsecured debt service       TDS = (all debt payments including the new facility + housing cost) / gross monthly income
Step 8  Limit                        Limit = min( Cap_band, income × multiplier, (max TDS × monthly income − existing payments) / payment factor )
Step 9  Overrides                    Low-side = approvals below the approve cut-off / applicants below it
                                     High-side = declines above the approve cut-off / applicants above it
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| WoE_i | Weight of evidence of the applicant's attribute in characteristic i | number | Pilot, from Bureau Gateway and internal data |
| β_i, β0 | Scorecard coefficients and intercept from development | number | model registry |
| PDO | Points to double the odds | points | parameter in Pilot |
| TargetScore, TargetOdds | Anchor point of the scale | points, ratio | parameter in Pilot |
| Cap_band | Maximum limit for the score band | CAD | limit matrix |
| multiplier | Share of gross annual income allowed as a limit | decimal | parameter |
| payment factor | Share of the limit assumed as a monthly payment, usually 3% for revolving credit | decimal | policy |

## Conventions

- **Characteristics.** The scorecard uses bureau attributes obtained through Bureau Gateway (delinquency history, utilization, time on file, inquiries) and internal attributes (deposit history at Tidewater). Prohibited grounds under human rights law are never inputs or close proxies.
- **Policy rules first.** Policy rules, such as a recent bankruptcy, a fraud alert or an unresolved identity check, are applied before the score and can decline or refer regardless of it. The thin-file referral rule is also applied before the score.
- **Cut-offs by product.** Each product has its own approve and decline cut-offs, because the loss tolerance differs.
- **Rounding.** Scores are shown as whole points. Limits are rounded down to the nearest 50 dollars.
- **Monitoring.** Population stability index below 0.10 is stable, 0.10 to 0.25 needs watching and over 0.25 triggers redevelopment. Discrimination is tracked with the Gini coefficient and the KS statistic, and calibration against actual default rates.
- **Overrides.** An underwriter may override a decision with a reason code and the authority in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*. Branch staff may not override a decline.
- **Adverse action.** A declined applicant receives the principal reasons, as the consumer reporting acts of the provinces require.

## Worked example

Illustrative values, not current parameters. A scorecard is scaled with 650 points at odds of 40 to 1 and 25 points to double the odds. Factor = 25 / ln(2) = 36.07 and Offset = 650 − 36.07 × ln(40) = 516.95. There are four characteristics and an intercept β0 of 3.9.

| Characteristic | β | WoE | Points |
|---|---|---|---|
| Bureau delinquency history | 0.82 | 0.65 | 183.6 |
| Utilization | 0.55 | −0.20 | 160.4 |
| Time on file | 0.40 | 0.30 | 168.7 |
| Inquiries | 0.30 | 0.10 | 165.5 |

1. L = 3.9 + 0.533 − 0.110 + 0.120 + 0.030 = 4.473.
2. Score = 516.95 + 36.07 × 4.473 = 678.2, the sum of the points.
3. Odds = exp(4.473) = 87.6 to 1 and PD = 1 / (1 + 87.6) = 1.13%.

Override example: in a month 4,200 applicants score below the approve cut-off and 126 are approved, a low-side rate of 3.0%. Of 9,800 above it, 490 are declined, a high-side rate of 5.0%.

## Parameters

The calibrated parameters are named here and valued in the *Retail Application Scorecard and Credit Limit Assignment: Parameter Schedule*:

- the scale, with target score, target odds and PDO;
- approve and decline cut-offs by product;
- the credit card limit matrix and income multiplier;
- override rate tolerances.

The bureau score auto-decline cut-offs and maximum debt service ratios by product are in the *Retail Credit Policy: Limits and Delegated Authorities Schedule* and the product pricing and risk documents.

## Controls and governance

The Head of Retail Credit Risk Strategy owns the method. Scorecards are models under the *Model Risk Management Policy*: independent validation before use, annual monitoring and redevelopment on the stability triggers. Cut-off changes follow the strategy change delegations in the Retail Credit Policy schedule. Pilot logs every decision with its inputs. Monthly reports on override rates go to the Head of Retail Credit Risk Strategy, and a rate above tolerance for two months running is reported to the Credit Risk Committee.

## Regulatory basis

The *Bank Act* and the *Financial Consumer Protection Framework Regulations* expect lenders to assess a client's ability to repay and the appropriateness of a product. OSFI's guidance on model risk management applies to scorecards, and the revised guideline widens its scope. The *Canadian Human Rights Act* and provincial human rights codes prohibit discrimination on listed grounds, provincial consumer reporting acts govern the use of bureau data and adverse action notices, and PIPEDA governs consent and use of personal information.

## Related documents

*Credit Card Application Decisioning*, *Credit Limit Increase with Express Consent*, *Credit card (all personal cards): Staff Operating Guide*, *Personal loan: Staff Operating Guide*.
