---
title: "Payment Limits, Cut-offs and Value Dating"
id: payment-limits-and-cutoffs
division: payments
classification: internal
doc_type: calculation-methodology
owner: "Head of Wires and High-Value Payments"
version: "2.4"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay decides the value date of a payment from its rail, cut-off and the business-day calendar, and how rolling client limits and settlement exposure are calculated."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway]
policies: [payments-risk-policy]
refers_to: [payment-limits-and-cutoffs-parameters, payments-risk-policy-limits-schedule]
related: [payment-limits-and-cutoffs-parameters, domestic-wire-operating-guide, lynx-payments-operating-guide, payments-canada-rules-compliance-mapping, payments-wires-and-high-value-payments-overview]
---

# Payment Limits, Cut-offs and Value Dating

## Purpose and scope

This methodology explains three calculations that Current performs on every outgoing payment: which business day the payment settles (its value date), whether the client still has room under the limit that applies to the payment, and how much unfunded settlement exposure Juniper Bay Payments carries for the client. It covers domestic and international wires, Lynx payments, EFT files, Real-Time Rail payments and email money transfers. Payments Operations and Wires and High-Value Payments use it to answer client queries, Treasury uses it to manage intraday liquidity, and Fraud Operations uses the limits as a first control. The numeric limits are in a confidential schedule, and the enterprise exposure limits are in the *Payments Risk Policy: Limits and Delegated Authorities Schedule*.

## Formula

```text
A. Value date
   Effective time = Time the instruction is complete (approved, repaired, and
                    released from any fraud or sanctions hold)
   If the rail is Real-Time Rail:           Value date = today (no cut-off)
   Otherwise, with Cut-off = rail cut-off for the product and currency:
     If Effective time <= Cut-off and today is a business day:  Value date = today
     Otherwise:  Value date = next business day after today
   Foreign currency wires add the currency's settlement lag (same day, T+1 or T+2)
   to the date above, counting business days in both countries.

B. Release deadline for a held payment
   Release deadline = Client cut-off - Release buffer

C. Rolling limit test (for each window w in: per payment, 24 hours, 7 days, 30 days)
   Available(w) = Limit(w) - SUM of released outgoing payments in window w
   Maximum sendable = MIN over w of Available(w)
   Accept if Amount <= Maximum sendable; otherwise decline or refer.

D. Settlement exposure for a client
   Exposure = SUM of outgoing payments released and not yet funded
            - SUM of incoming credits already received for the same value date
   Accept if Exposure + Amount <= Client exposure limit
   Early warning when Exposure + Amount >= Warning share x Client exposure limit
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Effective time | Time the payment is ready to release, in Eastern Time | Hour and minute | Current |
| Cut-off | Last time for same-day value on the rail and product | Eastern Time | Lynx Gateway, ACSS Gateway, Current calendar |
| Release buffer | Minutes before cut-off by which a held payment must be cleared | Minutes | Parameter schedule |
| Limit(w) | Client limit for a window, by segment and channel | CAD | Current client profile |
| Client exposure limit | Maximum unfunded intraday exposure for one client | CAD | Treasury limit file |
| Warning share | Percentage of the exposure limit that triggers an alert | % | Parameter schedule |

## Conventions

- **Business days:** a business day is a day on which the rail operates, so weekends and statutory holidays recognised by Payments Canada are excluded. Real-Time Rail runs every day and does not use the calendar. The calendar is loaded annually into Current and reviewed by Payments Operations each November.
- **Time zone:** all cut-offs are Eastern Time. A client in another zone sees the converted time in the channel.
- **Windows:** 24-hour, 7-day and 30-day windows roll back from the time of the new payment. A scheduled payment counts against the limit on the date it is released, not the date it was entered.
- **Holds:** a payment held for fraud or sanctions review is not counted against a limit until it is released, and a sanctions hold stops the clock for the cut-off.
- **Late files:** an EFT file received after the cut-off is value-dated to the next business day unless the file window rule in the schedule applies.
- **Returns:** returned payments restore the available limit on the date of the return.
- **Rounding:** limits and exposure are held in cents and compared without rounding.

## Worked example

Illustrative values, not current parameters. A personal client with illustrative email money transfer limits of CAD 3,000 per transaction, CAD 5,000 over 24 hours, CAD 12,000 over 7 days and CAD 25,000 over 30 days asks to send CAD 3,000. Released payments so far are CAD 2,100 in 24 hours, CAD 8,300 in 7 days and CAD 17,400 in 30 days.

1. Available per payment = 3,000; 24 hours = 5,000 - 2,100 = 2,900; 7 days = 12,000 - 8,300 = 3,700; 30 days = 25,000 - 17,400 = 7,600.
2. Maximum sendable = MIN(3,000, 2,900, 3,700, 7,600) = CAD 2,900. The request of CAD 3,000 is declined, and the client is told they can send up to CAD 2,900 now.

Value date: a client submits a domestic wire on Thursday, December 24, 2026 at 16:20, after an illustrative 16:00 cut-off. Friday, December 25 is a holiday, Saturday and Sunday are not business days, and Monday, December 28 is the observed Boxing Day holiday. The value date is Tuesday, December 29, 2026. The same instruction on a Real-Time Rail payment settles on December 24.

## Parameters

The calibrated parameters are the client limits for each segment and window (email money transfer, Real-Time Rail, wires), the release buffer before each cut-off, the early-warning share of the exposure limit and the late-file rule for EFT. Current values are in the *Payment Limits, Cut-offs and Value Dating: Parameter Schedule*. The public cut-off times for wires and EFT are published in the fee guides and product sheets.

## Controls and governance

The Head of Wires and High-Value Payments owns the method. Limits changes are approved by the Payments Risk Committee for segment limits and by the delegated approvers named in the *Payments Risk Policy: Limits and Delegated Authorities Schedule* for individual client increases. Payments Operations reconciles Current's value dates to the Lynx Gateway and ACSS Gateway settlement reports each day, and reports every payment that missed a cut-off because of an internal hold. Treasury monitors exposure intraday through Sounding Line. Limits are reviewed at least yearly, and temporary increases lapse automatically on their end date.

## Regulatory basis

Cut-offs and settlement follow the by-laws and rules of Payments Canada for Lynx, the Automated Clearing Settlement System and the Real-Time Rail, as described in the *Payments Canada Rules Compliance Mapping*. Operational resilience expectations for payments come from OSFI guidelines, and the Retail Payment Activities Act applies to Juniper Bay Payments' payment service activity as the Bank of Canada supervises it.

## Related documents

*Outgoing and incoming domestic wire: Staff Operating Guide*, *Lynx high-value payments: Staff Operating Guide*, *Real-time payments (Real-Time Rail): Staff Operating Guide*, *Wires and High-Value Payments: Unit Overview*.
