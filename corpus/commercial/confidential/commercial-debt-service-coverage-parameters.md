---
title: "Commercial Cash Flow and Debt Service Coverage: Parameter Schedule"
id: commercial-debt-service-coverage-parameters
division: commercial
classification: confidential:commercial
doc_type: parameter-schedule
owner: "Head of Commercial Credit Adjudication"
version: "2.3"
effective: 2026-03-02
review: 2026-09-02
summary: "Current calibrated coverage minimums, leverage maximums, add-back cap and stress shocks used in commercial debt service coverage analysis."
systems: [fathom, riskrate]
products: [commercial-term-loan]
policies: [wholesale-credit-policy]
refers_to: [commercial-debt-service-coverage]
related: [commercial-term-loan-pricing-and-parameters, commercial-credit-forum-minutes-2026-05, commercial-credit-forum-terms-of-reference]
---

# Commercial Cash Flow and Debt Service Coverage: Parameter Schedule

## Purpose and status

This schedule holds the current calibrated values for the method described in *Commercial Cash Flow and Debt Service Coverage*. It is confidential to Business and Commercial Banking. The values for rating band 5 to 6 match the Commercial Term Loan limits already set in *Commercial Term Loan: Pricing and Risk Parameters*; this schedule extends them to the other rating bands and to the stress cases. Fathom holds a copy of each value, and the Head of Commercial Credit Adjudication confirms the match after every change.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Minimum DSCR, rating 1 to 4 | 1.14x | 2026-03-02 | 1.18x | Commercial Credit Forum | Strong credits repay from refinancing capacity as well as cash flow |
| Minimum DSCR, rating 5 to 6 | 1.31x | 2025-09-01 | 1.28x | Commercial Credit Forum | Matches the Commercial Term Loan standard |
| Minimum DSCR, rating 7 to 8 | 1.46x | 2026-03-02 | 1.40x | Senior Credit Committee | Weaker credits need a wider cushion for volatility |
| Maximum total debt to EBITDA, rating 1 to 4 | 4.15x | 2026-03-02 | 4.00x | Commercial Credit Forum | Peer practice for investment-grade equivalents |
| Maximum total debt to EBITDA, rating 5 to 6 | 3.45x | 2025-09-01 | 3.60x | Commercial Credit Forum | Matches the Commercial Term Loan standard |
| Maximum total debt to EBITDA, rating 7 to 8 | 2.65x | 2026-03-02 | 2.90x | Senior Credit Committee | Reduces loss given default on weaker names |
| Maximum senior debt to EBITDA, rating 5 to 6 | 2.85x | 2026-03-02 | 3.00x | Commercial Credit Forum | Keeps room beneath senior lenders for subordinated capital |
| Minimum FCCR, all ratings | 1.12x | 2026-03-02 | 1.10x | Commercial Credit Forum | Applies where lease or rent obligations are material |
| Cyclical-sector DSCR add-on | 0.18x | 2026-03-02 | 0.12x | Commercial Credit Forum | Construction, hospitality, energy services and transport show wider cash flow swings |
| Cyclical-sector leverage reduction | 0.40x | 2026-03-02 | 0.30x | Commercial Credit Forum | Same sector set as the DSCR add-on |
| Add-back cap | 11.5% of reported EBITDA | 2026-03-02 | 15% | Commercial Credit Forum | Limits the weight of unverified one-time items |
| Downside case EBITDA reduction | 17.5% | 2026-03-02 | 15% | Senior Credit Committee | Aligned to the severity seen in the FY2026 sector reviews |
| Rate shock on floating-rate debt | 215 basis points | 2026-03-02 | 200 basis points | Senior Credit Committee | Reflects the rate move in the enterprise stress scenario |
| Minimum DSCR in the combined stress case | 1.02x | 2026-03-02 | 1.00x | Senior Credit Committee | The borrower must still cover debt service under stress |

## Review triggers

The schedule is reviewed every six months. An earlier review is triggered when: gross impaired loans in the mid-market portfolio rise by more than a quarter against plan; the Enterprise Stress Testing Policy scenarios change; the Commercial Credit Forum records three exceptions to the same threshold in one quarter; or the Model Risk Committee asks for a recalibration of the rating bands in RiskRate.

## Worked example with current values

A construction borrower (cyclical sector) is rated 6. Reported EBITDA is CAD 3,800,000 and management claims add-backs of CAD 520,000. The add-back cap is 11.5% of reported EBITDA, which is CAD 437,000, so adjudication allows CAD 437,000. Normalized EBITDA is CAD 4,237,000.

- Thresholds: minimum DSCR is 1.31x plus the 0.18x add-on, or 1.49x. Maximum total leverage is 3.45x less 0.40x, or 3.05x.
- Cash taxes 410,000, unfunded capex 380,000 and distributions 300,000 leave CAD 3,147,000. Debt service is interest 760,000 plus principal 1,000,000. DSCR is 1.79x, which passes.
- Funded debt is CAD 12,500,000, so total leverage is 2.95x, which passes.
- Combined stress: EBITDA falls 17.5% to CAD 3,495,525, leaving CAD 2,405,525 after the same outflows. Floating-rate debt of CAD 7,000,000 adds 215 basis points, or CAD 150,500, of interest. Stressed DSCR is 1.26x against a minimum of 1.02x, which passes.

## Governance

Changes are proposed by the Head of Commercial Credit Adjudication, reviewed by the Commercial Credit Forum and approved by the body shown in the table. The Chief Commercial Credit Officer signs the record. Staff must not share these values with clients or other institutions.
