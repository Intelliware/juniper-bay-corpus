---
title: "Readvanceable Mortgage Limit Recalculation and Review"
id: sop-heloc-limit-review
division: retail
classification: internal
doc_type: sop
owner: "Head of Mortgages and Home Equity"
version: "1.5"
effective: 2026-02-23
review: 2027-02-23
summary: "How nightly home equity line limit recalculation exceptions are cleared, and how limit increases, property revaluations and reductions are processed."
systems: [keelson, mooring-servicing]
products: [home-equity-line]
policies: [residential-mortgage-underwriting, fair-treatment]
refers_to: [heloc-interest-and-limit, heloc-interest-and-limit-parameters]
related: [home-equity-line-operating-guide, home-equity-line-pricing-and-parameters, sop-prime-rate-change-processing, sop-mortgage-underwriting-debt-service]
---

# Readvanceable Mortgage Limit Recalculation and Review

## Purpose

A Juniper Home Equity Line is readvanceable: its available limit rises as the amortizing mortgage is repaid and falls if the property value or the combined balance changes. This procedure shows how the overnight recalculation is monitored, and how staff handle requests to raise, reduce or re-test a limit.

## Scope

It covers home equity lines held in Keelson with a linked mortgage in Mooring Servicing. It does not cover initial qualification, which follows the *Mortgage Underwriting: Income Verification and Debt Service Ratios* procedure.

## Roles

| Role | Responsibility |
|---|---|
| Lending Operations Analyst | Clears the nightly exception report |
| Home Equity Underwriter | Decides limit increases and revaluations |
| Lending Operations Team Lead | Approves reductions and manual limit overrides |
| Valuation Coordinator | Orders and receives property valuations |
| Head of Lending Operations | Reviews monthly results |

## Trigger and frequency

The limit recalculation runs nightly in Keelson. The exception report is available by 07:00 ET and is cleared the same day. Limit increase requests and valuations are worked as they arrive.

## Before you start

You need Keelson and Mooring Servicing access, the exception report, and the methodology in *Home Equity Line Interest and Readvanceable Limit*. The caps and tolerances are in its *Parameter Schedule* and in *Juniper Home Equity Line: Pricing and Risk Parameters*.

## Procedure

1. **Open the exception report.** The Lending Operations Analyst opens the report: lines where the recalculated limit differs from the posted limit beyond tolerance, lines where the linked mortgage balance did not match, and lines over limit.
2. **Match balances.** For a balance mismatch, check the Mooring Servicing balance for the linked mortgage and correct a late posting; do not edit the limit.
3. **Resolve over-limit lines.** If the recalculated limit is below the drawn balance, flag the line as restricted so no new draws are allowed, and send it to the Team Lead.
4. **Treat reductions.** The Lending Operations Team Lead approves the reduction. The client is told by letter within the notice period in the credit agreement; the reduction does not take effect before that date unless there is fraud or a legal reason.
5. **Receive an increase request.** A request for a higher limit comes through the specialist and is logged in Keelson as a request. Express written consent from the client is on file before any increase, as the Bank Act requires.
6. **Re-qualify.** The Home Equity Underwriter re-tests income and debt service on the full proposed limit, and checks the combined limit against the caps in the parameter schedule.
7. **Order a valuation.** If the last valuation is older than the review interval in the parameter schedule, or the request is above the no-valuation ceiling, the Valuation Coordinator orders one.
8. **Decide.** The underwriter approves, counter-offers or declines in Keelson. An approved increase is registered if the security needs amending, and the Keelson limit is updated only after confirmation of registration.
9. **Handle revaluations.** If a valuation shows a fall, the underwriter reruns the recalculation; if it leads to a reduction go to step 4.
10. **Confirm.** Keelson shows the new limit and available credit; the analyst sends a confirmation to the client.

## Controls

- No limit field in Keelson can be changed without a linked approved request or exception ID.
- Manual limit overrides require the Team Lead and are reported monthly.
- Month-end reconciliation of total home equity limits to the general ledger memorandum accounts is signed by the Head of Lending Operations.

## Exceptions and escalation

Disputed valuations go to the Valuation Coordinator for a second opinion within three business days. A suspected fraudulent request is frozen and sent to Fraud Operations. Any reduction affecting a client with a vulnerability flag is reviewed by the Head of Lending Operations before notice.

## Records

Requests, consents, valuations and approvals are kept for the life of the line plus the period in the *Records Management and Retention Policy*.

## Service levels and measures

Exception report cleared by 16:00 ET. Increase decisions within three business days of complete documents. Measures: exception volume, ageing, and reductions notified on time.

## Related documents

*Juniper Home Equity Line: Staff Operating Guide*; *Home Equity Line Interest and Readvanceable Limit*; *Prime Rate Change Processing*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2025-07-14 | Valuation interval rule added | Head of Mortgages and Home Equity |
| 1.5 | 2026-02-23 | Express consent check made explicit | Head of Mortgages and Home Equity |
