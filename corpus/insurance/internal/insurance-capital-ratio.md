---
title: "Insurance Subsidiary Capital Ratio"
id: insurance-capital-ratio
division: insurance
classification: internal
doc_type: calculation-methodology
owner: "Head of Actuarial and Appointed Actuary"
version: "2.0"
effective: 2026-02-23
review: 2027-02-23
summary: "How Juniper Bay Insurance calculates the life insurance capital test total and core ratios, and compares them with the supervisory and internal targets."
systems: [actuarial-engine]
policies: [capital-management-policy]
refers_to: [insurance-capital-ratio-parameters, ifrs17-measurement]
related: [insurance-strategy-fy2027, insurance-actuarial-and-appointed-actuary-procedure, insurance-risk-committee-terms-of-reference, claims-reserving]
---

# Insurance Subsidiary Capital Ratio

## Purpose and scope

This methodology explains how Juniper Bay Insurance Company measures its capital strength under the Life Insurance Capital Adequacy Test (LICAT) set by the Office of the Superintendent of Financial Institutions (OSFI), and how the result is compared with the supervisory targets and the company's own targets. It applies to the legal entity's quarterly return and to the internal monitoring that supports the group's capital planning. The Appointed Actuary, the Chief Financial Officer, the Insurance Risk and Conduct Committee and the group's Asset-Liability Committee rely on it. Capital transfers to and from the group follow the Capital Management Policy.

## Formula

**Step 1. Base solvency buffer.**

```text
Base solvency buffer = (Credit risk + Market risk + Insurance risk + Segregated fund guarantee risk
                        + Operational risk − Credits for diversification, risk-sharing and qualifying reinsurance) × 1.05
```

The components are calculated from the company's assets, policy liabilities and exposures using the LICAT factors. The 1.05 is OSFI's scalar.

**Step 2. Capital resources.**

```text
Available capital = Tier 1 capital + Tier 2 capital
Surplus allowance and eligible deposits: counted in the numerator of the total ratio
```

**Step 3. Total ratio.**

```text
Total ratio = (Available capital + Surplus allowance + Eligible deposits) ÷ Base solvency buffer
```

**Step 4. Core ratio.**

```text
Core ratio = (Tier 1 capital + 70% × Surplus allowance + 70% × Eligible deposits) ÷ Base solvency buffer
```

**Step 5. Comparison with targets.**

```text
Headroom to a target ratio T = Numerator of the total ratio − T × Base solvency buffer
```

OSFI sets a supervisory target of 100% for the total ratio and 70% for the core ratio, and minimums of 90% and 55%. The company's own operating target is higher; the early-warning level is a level above the supervisory target at which management actions start.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Tier 1 and Tier 2 capital | Qualifying capital after deductions | CAD | Soundings, Anchor |
| Surplus allowance | Part of policy liabilities that counts as capital resources | CAD | Soundings |
| Eligible deposits | Qualifying deposits with the company | CAD | Anchor |
| Risk components | Credit, market, insurance, segregated fund and operational requirements | CAD | Soundings |
| Diversification and reinsurance credits | Reductions allowed in the buffer | CAD | Soundings |

## Conventions

- The ratio is struck at each quarter end and monitored monthly with an estimate. Policy liabilities are those measured under IFRS 17 as adjusted by the LICAT rules; see *IFRS 17 Insurance Contract Measurement*.
- OSFI's annual LICAT guideline applies; the factors in Soundings are updated for each version before the first quarter to which it applies.
- Amounts are in Canadian dollars, in thousands in the return. Ratios are expressed as percentages with one decimal place.
- Reinsurance credits depend on the reinsurer's registration and collateral; credits are removed for unregistered reinsurers without security.
- Dividends or capital transfers are tested in advance by recalculating the ratios on a pro forma basis.

## Worked example

Illustrative values, not current parameters. Amounts are in CAD millions.

1. Risk components: credit 85, market 40, insurance 120, segregated fund guarantee 0 and operational 18, a total of 263. Credits for diversification and reinsurance of 52 leave 211. Base solvency buffer = 211 × 1.05 = 221.6.
2. Tier 1 capital is 190 and Tier 2 is 60, so available capital is 250. The surplus allowance is 55 and eligible deposits are 15.
3. Total ratio = (250 + 55 + 15) ÷ 221.6 = 144.4%.
4. Core ratio = (190 + 0.70 × 55 + 0.70 × 15) ÷ 221.6 = (190 + 38.5 + 10.5) ÷ 221.6 = 107.9%.
5. Against the OSFI supervisory target of 100%, headroom = 320 − 221.55 = 98.45. Against an assumed internal target of 140%, headroom = 320 − 1.40 × 221.55 = 9.83.
6. The company can pay a dividend of up to 9.83 without falling below that assumed internal target, before considering the early-warning level.

## Parameters

The calibrated parameters are the internal target for the total ratio, the internal target for the core ratio, the early-warning level and the escalation level. The supervisory targets and minimums above are public OSFI values. Current internal values are in the *Insurance Subsidiary Capital Ratio: Parameter Schedule*. The FY2027 planning target is also in *Insurance Strategy FY2027*. This document states no internal value.

## Controls and governance

The Head of Actuarial and Appointed Actuary owns the method. The quarterly LICAT return is prepared in Soundings, reviewed by a second actuary and Finance, approved by the Appointed Actuary and reported to the Insurance Risk and Conduct Committee and the Asset-Liability Committee. A breach of the early-warning level starts the escalation steps in the Capital Management Policy. Models are validated under the Model Risk Management Policy.

## Regulatory basis

OSFI's LICAT Guideline sets the capital requirements for federally regulated life insurers, and the Insurance Companies Act requires adequate capital and liquidity. The Appointed Actuary reports on the company's financial condition to the Board in line with OSFI and Canadian Institute of Actuaries requirements.

## Related documents

*IFRS 17 Insurance Contract Measurement*, *Insurance Strategy FY2027*, *Actuarial and Appointed Actuary: Quarterly IFRS 17 Close and Reserve Review Procedure*, *Insurance Risk and Conduct Committee: Terms of Reference*, *Claims Reserving and Incurred But Not Reported*.
