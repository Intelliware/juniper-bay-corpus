---
title: "Mortgage Renewal and Straight Switch"
id: sop-mortgage-renewal-and-switch
division: retail
classification: internal
doc_type: sop
owner: "Head of Mortgages and Home Equity"
version: "1.6"
effective: 2026-01-12
review: 2027-01-12
summary: "How renewal notices, rate offers, incoming straight switches and outgoing transfers are handled in Mooring Servicing and Lighthouse."
systems: [mooring-servicing, lighthouse]
products: [fixed-mortgage, variable-mortgage]
policies: [residential-mortgage-underwriting, fair-treatment]
refers_to: [mortgage-debt-service-qualification, mortgage-debt-service-qualification-parameters, mortgage-payment-calculation, mortgage-payment-calculation-parameters]
related: [sop-mortgage-rate-hold-and-commitment, sop-mortgage-prepayment-quote-and-discharge, fixed-mortgage-operating-guide, variable-mortgage-operating-guide]
---

# Mortgage Renewal and Straight Switch

## Purpose

This procedure explains how Juniper Bay renews maturing mortgages on time, offers clients a fair rate, and processes straight switches in and out without breaking the renewal-notice rules.

## Scope

It covers conventional and insured mortgages in Mooring Servicing reaching the end of a term, and incoming or outgoing transfers where the amount borrowed does not increase. A switch with new money or a longer amortization is treated as a new application and follows *Mortgage Underwriting: Income Verification and Debt Service Ratios*.

## Roles

| Role | Responsibility |
|---|---|
| Renewal Analyst | Generates notices and offers, monitors responses |
| Mortgage Specialist | Speaks with clients, negotiates within pricing authority |
| Servicing Officer | Updates terms in Mooring Servicing |
| Switch Desk Analyst | Handles incoming and outgoing straight switches |
| Head of Mortgage Servicing | Approves exceptions and reviews monthly results |

## Trigger and frequency

The renewal cycle runs daily. Mooring Servicing lists every mortgage reaching maturity in the coming 150 days; the Renewal Analyst works the list each morning by 09:30 ET.

## Before you start

You need the current rate sheet, the client's Lighthouse contact preferences and, for any rate change, a view of the *Fixed-Rate Mortgage: Pricing and Risk Parameters* discount authority that applies to your role.

## Procedure

1. **Produce the renewal statement.** For each mortgage reaching the notice window, Mooring Servicing generates a renewal statement showing balance, current rate, maturity date and the renewal rates on offer. Federal rules require it to reach the client at least 21 days before maturity; the Bank's own target is 90 days ahead.
2. **Deliver by preference.** The Renewal Analyst sends the statement by Shorefront message, email or mail according to the Lighthouse preference. Failed email or returned mail is reworked within two business days.
3. **Log client response.** Responses are recorded in Lighthouse as accept, negotiate, decline or no response.
4. **Negotiate.** A client who calls goes to a Mortgage Specialist, who may move the rate only within the discount authority and pricing guardrails in the parameter schedule.
5. **Process acceptance.** The Servicing Officer enters the new term, rate and payment frequency in Mooring Servicing. The payment is recalculated using the method in *Fixed-Rate Mortgage Payment Calculation*.
6. **Handle silence.** If there is no reply by 30 days before maturity the Renewal Analyst makes one outbound call and sends a reminder. If the client still does not reply the mortgage renews at the standard open-to-term default set out in the mortgage terms; the analyst records the reason.
7. **Incoming straight switch.** The Switch Desk Analyst confirms the transfer is a straight switch: same balance, no increase in amortization, no new money beyond the allowed costs. For an uninsured switch the qualifying-rate stress test does not apply; confirm this in line with *Mortgage Debt Service Ratios and Qualifying Rate*. A switch of an insured mortgage keeps its insurance.
8. **Verify the incoming file.** Confirm the transferring lender's discharge statement, identity through Mariner KYC records, and the property title search.
9. **Outgoing switch.** On receipt of a discharge request from another lender the Switch Desk Analyst issues a payout statement within the statutory time, using *Prepayment Charge Quote, Payout and Discharge*.

## Controls

- A daily report of mortgages inside 21 days of maturity with no statement sent is cleared the same day.
- Rate changes outside authority are blocked in Mooring Servicing.
- A second analyst checks every switch file against a checklist before the term is booked.

## Exceptions and escalation

If a statement was late, the Head of Mortgage Servicing decides on remedies, including renewing at the lower of the offered rate and the contract rate. Complaints follow *Complaint Handling and Escalation*. Clients in financial difficulty are moved to hardship handling instead of being offered a standard renewal.

## Records

Renewal statements, delivery evidence, call notes and switch checklists are held for the period in the *Records Management and Retention Policy*.

## Service levels and measures

Statements sent by the 90-day target for the large majority of renewals; no statement may go late against the legal 21-day limit. Measures: statement timeliness, retention rate, switch turnaround and complaints.

## Related documents

*Mortgage Debt Service Ratios and Qualifying Rate*; *Fixed-Rate Mortgage Payment Calculation*; *Prepayment Charge Quote, Payout and Discharge*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.5 | 2025-02-10 | Added uninsured straight-switch exemption | Head of Mortgages and Home Equity |
| 1.6 | 2026-01-12 | Reminder call added at 30 days | Head of Mortgages and Home Equity |
