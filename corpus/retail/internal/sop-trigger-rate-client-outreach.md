---
title: "Trigger Rate Monitoring and Client Outreach"
id: sop-trigger-rate-client-outreach
division: retail
classification: internal
doc_type: sop
owner: "Head of Mortgages and Home Equity"
version: "1.3"
effective: 2026-05-04
review: 2027-05-04
summary: "How the daily trigger rate report is worked and how clients on fixed-payment variable-rate mortgages are contacted and offered options."
systems: [mooring-servicing, lighthouse, notify]
products: [variable-mortgage]
policies: [fair-treatment, privacy-policy]
refers_to: [variable-rate-mortgage-trigger-rate, variable-rate-mortgage-trigger-rate-parameters]
related: [sop-prime-rate-change-processing, variable-mortgage-pricing-and-parameters, variable-mortgage-operating-guide, sop-hardship-arrangements]
---

# Trigger Rate Monitoring and Client Outreach

## Purpose

Clients with a fixed-payment variable-rate mortgage can reach a point where their payment no longer covers the interest. This procedure describes how Juniper Bay finds those clients each day, contacts them in good time and records the option they choose.

## Scope

It applies to fixed-payment variable-rate mortgages serviced in Mooring Servicing. Adjustable-payment mortgages are recalculated on each prime change and are not monitored here.

## Roles

| Role | Responsibility |
|---|---|
| Servicing Analyst | Reviews the daily report and starts outreach |
| Retention Specialist | Speaks with clients and agrees options |
| Servicing Team Lead | Approves amortization extensions and payment exceptions |
| Client Communications Lead | Owns the Signal Flag templates |
| Head of Mortgage Servicing | Reviews weekly results and unresolved cases |

## Trigger and frequency

The trigger rate report runs every business day at 06:00 ET. Outreach begins on the report date for any mortgage newly at or above its trigger rate, or newly inside the warning band set in *Variable-Rate Mortgage Repricing and Trigger Rate: Parameter Schedule*.

## Before you start

You need the daily report from Mooring Servicing, Lighthouse access to see contact preferences, a vulnerability flag if one exists, and the option menu below.

## Procedure

1. **Open the report.** The Servicing Analyst downloads the report and filters out mortgages already in an open outreach case.
2. **Check flags.** In Lighthouse, check for a hardship case, a complaint or a vulnerability flag. A client with a flag is routed to the Retention Specialist team for a call rather than a standard message.
3. **Send the first notice.** Client Communications sends the first notice through Signal Flag, and by letter where there is no email consent. The notice explains the position in plain words and gives the telephone number for the retention line.
4. **Call within three business days.** The Retention Specialist calls the client. If there is no answer, leave a message that contains no balance details, and try again on a different day and time.
5. **Explain the options.** The specialist describes each: a lump-sum payment; an increase to the regular payment; conversion to a fixed rate; or an amortization extension. Costs and effects on total interest are explained for each. No option is pushed over another.
6. **Record the decision.** The specialist logs the choice in Lighthouse and sends the change to Mooring Servicing: new payment, new term or extension. A conversion goes through the renewal desk.
7. **Approve extensions.** The Servicing Team Lead approves an amortization extension in Mooring Servicing, confirming it follows the approved extension rules and no interest is charged on interest as a result.
8. **Follow up.** If the client has not chosen within the follow-up interval in the parameter schedule, a second notice and a second call follow. A third unsuccessful attempt closes the outreach as unresponsive and sets a reminder to re-test at the next prime change.
9. **Close the case.** Mooring Servicing shows the mortgage clear of trigger status, or the case is escalated.

## Controls

- Every mortgage on the report is accounted for by end of day as contacted, flagged or closed.
- Team Lead sample of ten percent of calls each month for plain-language checks.
- Templates are approved by Compliance and the Head of Mortgages and Home Equity.

## Exceptions and escalation

Clients who say they cannot afford a higher payment are referred to hardship handling in *Financial Hardship Arrangements*. A client who disputes the position is dealt with under the complaints procedure. Any mortgage that reaches its trigger point without contact is reported to the Head of Mortgage Servicing the next business day.

## Records

Reports, notices, call notes, option chosen and approvals are kept in Lighthouse and Mooring Servicing under the *Records Management and Retention Policy*.

## Service levels and measures

First notice on the report date; first call attempt within three business days. Measures: contact rate, share resolved before the trigger point, option mix and complaints.

## Related documents

*Prime Rate Change Processing*; *Financial Hardship Arrangements*; *Variable-Rate Mortgage: Staff Operating Guide*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.2 | 2025-04-14 | Vulnerability check added | Head of Mortgages and Home Equity |
| 1.3 | 2026-05-04 | Three-attempt close-out rule | Head of Mortgages and Home Equity |
