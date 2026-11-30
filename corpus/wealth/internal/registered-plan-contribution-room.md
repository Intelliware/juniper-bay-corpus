---
title: "Registered Plan Contribution Room and Grants"
id: registered-plan-contribution-room
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Financial Planning"
version: "2.2"
effective: 2026-01-05
review: 2027-01-05
summary: "How Juniper Bay Wealth calculates RRSP, TFSA, FHSA and RESP contribution room, education grants and over-contribution tax, using public Canada Revenue Agency values for 2026."
systems: [compass, ballast, tidewater]
policies: [suitability-standard]
refers_to: [sop-registered-contributions-and-overcontributions, sop-resp-grants-and-eap]
related: [wealth-financial-planning-procedure, financial-planning-operating-guide, rrif-minimum-and-withholding, sop-rrif-conversion]
---

# Registered Plan Contribution Room and Grants

## Purpose and scope

This methodology shows how advisors, financial planners and Wealth Operations work out how much a client may contribute to a Registered Retirement Savings Plan (RRSP), Tax-Free Savings Account (TFSA), First Home Savings Account (FHSA) and Registered Education Savings Plan (RESP), and how education grants and over-contribution tax are calculated. Every value in this document is a public Canada Revenue Agency (CRA) or federal program value for 2026; Juniper Bay sets no calibrated parameters of its own here, so there is no parameter schedule. The client's own CRA My Account room is always authoritative. Compass shows room estimates, Ballast holds contributions, and Tidewater holds the deposit account side.

## Formulas

**RRSP deduction limit for 2026.**

```text
RRSP room = lesser of (18% × 2025 earned income, CAD 33,810)
            − 2025 pension adjustment (PA)
            − past service pension adjustment
            + pension adjustment reversal (PAR)
            + unused room carried forward
```

**TFSA room for 2026.**

```text
TFSA room = CAD 7,000 annual limit
            + unused room carried forward
            + withdrawals made in 2025 (re-credited on January 1, 2026)
```

A client who has been eligible since 2009 has cumulative room of CAD 109,000 in 2026 before contributions and withdrawals.

**FHSA participation room for 2026.**

```text
FHSA room = 8,000 + carry-forward (lesser of unused prior room and 8,000)
Maximum in one year = 16,000.  Lifetime limit = 40,000.   (Canadian dollars)
```

**RESP Canada Education Savings Grant (CESG).**

```text
Basic CESG = 20% × eligible contributions, to CAD 500 for a year's new grant room
With carried-forward grant room, up to CAD 1,000 in a year (contribute CAD 5,000)
Additional CESG = 10% or 20% of the first CAD 500 contributed, by family income
Lifetime CESG limit = CAD 7,200 per beneficiary
```

**Over-contribution tax.**

```text
RRSP: 1% a month on the excess above a CAD 2,000 buffer
TFSA: 1% a month on the highest excess in the month
FHSA: 1% a month on the excess
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Earned income | Employment, net self-employment, net rental, taxable support received and similar income | CAD | Client's notice of assessment |
| PA, PAR | Pension adjustment from the T4 and any reversal | CAD | CRA notice of assessment |
| Carry-forward | Unused room from prior years | CAD | CRA My Account, Compass |
| Contributions and withdrawals | Amounts deposited or taken out | CAD | Ballast, Tidewater |
| Grant room | Unused CESG room until the year the beneficiary turns 17 | CAD | Grant statements |

## Conventions

- RRSP contributions made in the first 60 days of the year can be deducted for the prior year; the deadline is usually March 1 or 2. An RRSP must mature by December 31 of the year the holder turns 71.
- A TFSA withdrawal is re-credited on January 1 of the next year, not at once. A client who puts the money back in the same year may over-contribute unless there is spare room.
- FHSA carry-forward starts only after the account is opened. The participation period ends after 15 years, or at the end of the year the holder turns 71, whichever is first.
- RESP unused grant room accrues until the end of the year the beneficiary turns 17, with extra conditions on contributions in the year the beneficiary turns 16 or 17. The additional grant has no carry-forward.
- Rounding is to the dollar; tax on an over-contribution is computed per month, with a part month counting as a full month.

## Worked examples

1. **RRSP.** Earned income for 2025 is CAD 160,000, so 18% is 28,800, below the 33,810 limit. PA is 6,500 and carry-forward is 4,200. Room = 28,800 − 6,500 + 4,200 = CAD 26,500. A client earning CAD 210,000 would hit the limit: 18% is 37,800, so the cap of 33,810 applies before the PA.
2. **TFSA.** A client eligible since 2009 has contributed a net CAD 96,000 over their lifetime and withdrew CAD 12,000 in 2025. Room for 2026 = 109,000 − 96,000 + 12,000 = CAD 25,000.
3. **FHSA.** An account opened in 2025 received CAD 5,000 in 2025. Unused 2025 room of 3,000 carries forward, so 2026 room = 8,000 + 3,000 = 11,000 in Canadian dollars.
4. **Over-contribution.** A client with RRSP room of 26,500 contributes 31,000. The excess is 4,500, and after the 2,000 buffer 2,500 is taxable at 1% a month: CAD 25 a month until corrected.
5. **RESP.** Contributing 2,500 (Canadian dollars) earns a basic CESG of 20% = CAD 500. A family with two years of unused grant room that contributes CAD 5,000 in one year earns 20% × 5,000 = CAD 1,000. The additional CESG of 20% on the first CAD 500 adds CAD 100 where family income qualifies.

## Parameters

There are no Juniper Bay calibrated parameters. The public values above change each year; Financial Planning updates this document every January from the CRA's published limits and from federal program announcements. The room data in Compass is refreshed when clients consent to the CRA's data link, and unconfirmed estimates show a warning.

## Controls and governance

The Head of Financial Planning owns this method. Wealth Operations monitors contributions against room data each day and follows *Registered Contributions and Over-Contributions* (SOP), which sets the correction steps. RESP grants and withdrawals follow *RESP Grants and Educational Assistance Payments* (SOP). Compass calculations are tested every January against the CRA's published values.

## Regulatory basis

The rules come from the Income Tax Act (section 146 for RRSPs, 146.2 for TFSAs, 146.6 for FHSAs and 146.1 for RESPs), the Canada Education Savings Act and the CRA's published limits. Advisors must also meet suitability and best-interest duties under the Suitability and Best Interest Standard.

## Related documents

*Financial Planning: Comprehensive Plan Preparation and Review Procedure*, *Financial Planning: Staff Operating Guide*, *RRIF Minimum Withdrawals and Withholding Tax*, *RRIF Conversion* (SOP).
