---
title: "CORRA Fixings and Interest Rate Resets"
id: sop-corra-rate-reset
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Capital Markets Middle Office"
version: "1.7"
effective: 2026-03-02
review: 2027-03-02
summary: "How daily CORRA fixings are captured, compounded rates are calculated with lookback, payment notices are issued and fallbacks applied."
systems: [crestline, fathom, market-data-hub]
policies: [trading-limits-policy]
refers_to: [corra-compounding]
related: [sop-syndicated-loan-agency, rates-derivatives-operating-guide, corporate-lending-operating-guide, capital-markets-capital-markets-middle-office-overview]
---

# CORRA Fixings and Interest Rate Resets

## Purpose

Since the Canadian Dollar Offered Rate (CDOR) was permanently discontinued after 28 June 2024, floating-rate loans and swaps in Canadian dollars reference the Canadian Overnight Repo Rate Average (CORRA). This procedure sets how the Middle Office captures each day's CORRA, compounds it over an interest period with the lookback convention, and issues notices to clients and counterparties.

## Scope

CORRA-based derivatives in Crestline and CORRA-based loans serviced for Corporate Banking. Syndicated loan agency notices are covered by *Syndicated Loan Agency Administration*.

## Roles

| Role | Responsibility |
|---|---|
| Rates operations analyst | Captures the fixing, runs the calculation, prepares notices |
| Rates operations reviewer | Independent check of every calculated rate |
| Corporate Banking loan administrator | Accepts the rate for loan interest in the loan system |
| Head of Capital Markets Middle Office | Owns the procedure |

## Trigger and frequency

A fixing is captured each Canadian business day after the administrator publishes it, normally the following morning. Rates are calculated for each interest period at its end, and notices go out before payment.

## Before you start

You need Ticker access for the administrator's published CORRA and the compounded index, the calendar of interest periods in Crestline and Fathom, and the lookback setting for each contract.

## Procedure

1. **Capture the fixing.** The analyst loads the published CORRA for each business day into Crestline from Ticker, checking the value against the administrator's website on a second screen.
2. **Verify.** The reviewer checks that no day is missing and no value changed from a previously published one. Missing values are chased before any calculation.
3. **Apply the lookback.** For contracts with a lookback of two business days and an observation shift, each day's rate applied is the rate from two business days earlier, and the number of days it applies for is the number of calendar days of the corresponding business day period, with three for a weekend.
4. **Compound.** For each interest period, multiply one plus the daily rate times the days applied divided by 365, subtract one, then scale by 365 over the days in the period. Where the contract uses the published CORRA compounded index, compute (end index divided by start index minus one) times 365 over days.
5. **Reconcile the two methods.** Where both are available, the reviewer compares the daily-compounded rate with the index-based rate. A difference beyond rounding is investigated before notices go out.
6. **Add margin and spread.** For loans, add the margin and any credit adjustment spread for legacy conversions, then calculate interest on the principal using actual days over 365.
7. **Issue notices.** Send the rate and interest notice to the client or counterparty before the payment date in Crestline or Fathom, and give the loan administrator the amount to bill.
8. **Fallback.** If the administrator's value is not published, apply the contract's fallback: the previous available rate or the rate in the fallback clause. Record the reason and tell the desk head.

## Controls

Four-eyes on every calculated rate; the calculation tool is the only permitted source and spreadsheets are not used for notices; a monthly sample of notices is recalculated by Finance.

## Exceptions and escalation

A missing fixing, a mismatch with the index, a dispute from a client or a contract whose fallback clause is unclear goes to the Head of Capital Markets Middle Office and Legal. Any correction after a notice is issued needs the desk head's approval and a corrected notice.

## Records

Fixings, calculations, reviewer sign-off and notices are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Notices issued before payment dates, rate corrections after notice, reconciliation breaks between methods.

## Related documents

*CORRA Compounded in Arrears*, *Corporate Lending: Staff Operating Guide*, *Syndicated Loan Agency Administration*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.6 | 2025-04-14 | Index reconciliation added | Head of Capital Markets Middle Office |
| 1.7 | 2026-03-02 | Fallback step clarified | Head of Capital Markets Middle Office |
