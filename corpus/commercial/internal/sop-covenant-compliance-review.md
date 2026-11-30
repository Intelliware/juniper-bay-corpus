---
title: "Financial Covenant Testing and Compliance Certificate Review"
id: sop-covenant-compliance-review
division: commercial
classification: internal
doc_type: sop
owner: "Head of Commercial Credit Adjudication"
version: "1.4"
effective: 2026-01-12
review: 2027-01-12
summary: "How Credit Administration tracks compliance certificates, recalculates financial covenants and manages breaches, waivers and amendment fees."
systems: [fathom]
policies: [credit-risk-policy]
refers_to: [commercial-debt-service-coverage, commercial-debt-service-coverage-parameters]
related: [sop-commercial-credit-application, sop-annual-credit-review, sop-watchlist-and-transfer-to-special-loans, commercial-commercial-credit-adjudication-procedure]
---

# Financial Covenant Testing and Compliance Certificate Review

## Purpose

Financial covenants only protect the bank if someone tests them. This procedure explains how the bank collects each borrower's compliance certificate, recalculates the covenants from the underlying statements rather than trusting the borrower's arithmetic, and deals with a breach quickly and consistently.

## Scope

All commercial facilities with financial covenants recorded in Fathom. Reporting covenants (late statements) are in scope; negative covenants such as limits on distributions are checked against the same certificate. Borrowing base reporting is covered separately in *Borrowing Base Certificate Monitoring and Field Exams*.

## Roles

| Role | Responsibility |
|---|---|
| Covenant Analyst, Credit Administration | Tracks due dates, recalculates, records results |
| Relationship Director | Obtains late items, discusses breaches with the client |
| Credit Adjudicator | Decides on waivers within authority; recommends amendments |
| Senior Credit Adjudicator | Approves waivers above adjudicator authority |
| Head of Commercial Credit Adjudication | Owns the procedure; receives the monthly exceptions report |

## Trigger and frequency

Each covenant has a test frequency (usually quarterly on a rolling four-quarter basis) and a due date recorded in the Fathom covenant schedule at set-up. The Covenant Analyst works the due-date queue every business morning.

## Before you start

- The credit agreement definitions as keyed into Fathom, including the treatment of lease liabilities and the cap on non-recurring add-backs.
- The borrower's compliance certificate, the financial statements it relies on and the reconciliation between them.
- The method in *Commercial Cash Flow and Debt Service Coverage*; where a credit agreement defines a ratio differently, the agreement governs.

## Procedure

1. **Review the due-date queue.** The Covenant Analyst opens the Fathom queue each morning and lists certificates due within ten days, due today and overdue.
2. **Remind.** Ten days before the due date Fathom sends a reminder to the borrower contact; the Relationship Director is copied.
3. **Chase overdue items.** On the first business day after the due date the analyst notifies the Relationship Director. If nothing is received after five business days, a late-reporting default is recorded in Fathom and the Relationship Director informs the client in writing.
4. **Receive and log.** On receipt the analyst logs the certificate, checks that an authorised signing officer certified it and that the statements are the correct period.
5. **Recalculate.** The analyst recalculates each covenant from the statements using the agreement's definitions, not the borrower's figures, and records the result and headroom in Fathom.
6. **Compare.** A difference between the borrower's figure and the bank's recalculation is investigated. A difference that changes a pass to a fail is treated as a breach.
7. **If all covenants pass,** the analyst marks the test complete and the next test date rolls forward automatically.
8. **If a covenant is breached,** the analyst flags the facility Breach in Fathom the same day and sends the case to the Credit Adjudicator with the calculation. The Relationship Director contacts the client within two business days.
9. **Decide the response.** The Credit Adjudicator chooses one of: waiver for the period, covenant reset by amendment, reservation of rights letter, or referral to the watchlist (see *Watchlist Management and Transfer to Special Loans*). The decision and its authority level are recorded in the Fathom decision log.
10. **Document.** A waiver or amendment is papered by Credit Administration and counter-signed by the borrower before it is effective. An amendment fee is applied under the product's pricing schedule and the waiver letter states that it is limited to the period named.
11. **Update ratings.** Where a breach is not cured in the next test the Relationship Director triggers a rating review in RiskRate.

## Controls

- Recalculation by a person independent of the originator.
- Fathom prevents a facility with an open breach from showing as compliant on the monthly report.
- A second analyst reviews all recalculations that produce headroom under a tolerance set by the unit.
- Waivers are never given verbally; every waiver is a signed letter in Fathom.

## Exceptions and escalation

A repeat breach (two consecutive tests) goes to the Senior Credit Adjudicator and the Head of Special Loans and Workout for a transfer decision. A breach on a facility above the adjudicator's authority is escalated to the Commercial Credit Forum.

## Records

Certificates, recalculations, waiver letters and correspondence are held in Fathom and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Certificates recalculated within three business days of receipt; breaches flagged the same day; share of certificates received on time; number of facilities in unresolved breach by age.

## Related documents

*Commercial Credit Application and Adjudication*; *Annual Credit Review and Risk Rating Refresh*; *Commercial Credit Adjudication: Unit Overview*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.3 | 2025-01-13 | Added second-analyst review of thin headroom | Head of Commercial Credit Adjudication |
| 1.4 | 2026-01-12 | Reminder moved to ten days | Head of Commercial Credit Adjudication |
