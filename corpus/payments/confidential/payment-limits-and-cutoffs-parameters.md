---
title: "Payment Limits, Cut-offs and Value Dating: Parameter Schedule"
id: payment-limits-and-cutoffs-parameters
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Wires and High-Value Payments"
version: "2.4"
effective: 2026-03-01
review: 2027-03-01
summary: "Current email money transfer limits by segment, internal release buffers before cut-off, the exposure early-warning share and the EFT late-file rule, with pointers to the other limits that Current enforces."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway]
policies: [payments-risk-policy]
refers_to: [payment-limits-and-cutoffs, payments-risk-policy-limits-schedule]
related: [payment-limits-and-cutoffs, domestic-wire-pricing-and-parameters, international-wire-pricing-and-parameters, rtr-payments-pricing-and-parameters, lynx-payments-pricing-and-parameters]
---

# Payment Limits, Cut-offs and Value Dating: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values named in *Payment Limits, Cut-offs and Value Dating*. It is confidential to Juniper Bay Payments. The limits are configured in Current by segment and are applied by Payments Operations; staff do not disclose them to clients. Limits for wires, Lynx and Real-Time Rail are held with each product in its *Pricing and Risk Parameters* document, and the enterprise exposure limits are in the *Payments Risk Policy: Limits and Delegated Authorities Schedule*. They are listed here only so that the whole structure can be seen in one place.

## Email money transfer limits by segment

| Segment | Per transaction | Rolling 24 hours | Rolling 7 days | Rolling 30 days |
|---|---|---|---|---|
| Personal, standard plans | CAD 3,250 | CAD 4,750 | CAD 11,500 | CAD 21,750 |
| Personal, premium plans | CAD 7,250 | CAD 9,500 | CAD 18,500 | CAD 33,000 |
| Business | CAD 15,750 | CAD 31,500 | CAD 78,000 | CAD 190,000 |

All values took effect on 2026-03-01 and replaced limits of CAD 3,000, CAD 4,500, CAD 10,500 and CAD 20,000 for standard personal plans (premium and business segments were raised by a similar margin). The Payments Risk Committee approved them because the fraud loss rate on the channel had fallen and clients' average payment size had risen. A payment to a recipient first added less than 24 hours earlier is limited to CAD 1,850, whatever the segment.

## Other values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Release buffer, domestic wire (client cut-off 4:00 p.m. ET) | 17 minutes | 2026-03-01 | 20 minutes | Head of Wires and High-Value Payments | Time to move a wire from the release queue to Lynx Gateway |
| Release buffer, international wire (client cut-off 2:00 p.m. ET) | 24 minutes | 2026-03-01 | 24 minutes | Head of Wires and High-Value Payments | Correspondent message validation takes longer |
| Release buffer, Lynx client instruction (internal cut-off 5:45 p.m. ET) | 13 minutes | 2026-03-01 | 15 minutes | Head of Wires and High-Value Payments | Treasury needs time to confirm the settlement position |
| EFT late-file window | A file whose transmission began before the cut-off is accepted if it completes within 22 minutes | 2026-03-01 | 15 minutes | Head of Payments Operations | Large files can take longer to receive |
| Exposure early-warning share | 82.5% of the client exposure limit | 2026-03-01 | 80% | Payments Risk Committee | Gives Treasury time to call the client before the limit is reached |

## Limits held in other documents

For reference, the current values that Current enforces are: the standard single-client daily payments exposure limit of CAD 14.0 million from 1 November 2026 (CAD 12.5 million before, and up to CAD 18.0 million for up to 5 business days with the approval of the Head of Payments Operations); the default daily outgoing domestic wire limit of CAD 1,925,000 and international wire limit of CAD 1,360,000; and for a new Real-Time Rail client CAD 5,000 per payment and CAD 17,500 per day for the first 30 days. Standard Real-Time Rail limits of CAD 25,000 per payment and CAD 100,000 per day are public.

## Review triggers

The Head of Wires and High-Value Payments reviews the schedule at least once a year and sooner when:

- A cut-off changes at Payments Canada, or a release-queue incident causes more than 5 payments to miss a cut-off in one month.
- Email money transfer fraud loss rises for two consecutive months, or declines by enough to support higher limits.
- Treasury reports that the early warning fired on more than 10 clients in a month.
- The Payments Risk Committee changes the enterprise exposure limit.

## Worked example with current values

A premium-plan client asks to send CAD 7,250 by email money transfer to a recipient added three days ago. Released payments are CAD 3,800 in 24 hours, CAD 9,900 in 7 days and CAD 20,100 in 30 days.

1. Available per transaction = 7,250; 24 hours = 9,500 - 3,800 = 5,700; 7 days = 18,500 - 9,900 = 8,600; 30 days = 33,000 - 20,100 = 12,900.
2. Maximum sendable = CAD 5,700, so the request is declined and the client is offered CAD 5,700. Had the recipient been added 5 hours earlier, the maximum would have been CAD 1,850.

For exposure, a business client has CAD 11,200,000 of unfunded exposure against the CAD 14.0 million limit, and asks to release a CAD 2,300,000 wire. Exposure after the payment is CAD 13,500,000, which is inside the limit. The early-warning level is 82.5% of CAD 14,000,000 = CAD 11,550,000, so Treasury is alerted when the payment is accepted.
