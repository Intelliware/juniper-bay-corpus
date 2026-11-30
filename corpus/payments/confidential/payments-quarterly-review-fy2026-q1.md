---
title: "Payments Quarterly Business Review – FY2026 Q1"
id: payments-quarterly-review-fy2026-q1
division: payments
classification: "confidential:payments"
doc_type: quarterly-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-03-10
summary: "Payments results for fiscal Q1 2026 (November 2025 to January 2026) against plan, with KPIs, risk and control issues and actions."
systems: [current, rtr-gateway, lynx-gateway, beacon, breakwater]
related: [payments-strategy-fy2027, payments-quarterly-review-fy2026-q2, payments-incident-review-01, payments-risk-committee-minutes-2026-01]
---

# Payments Quarterly Business Review – FY2026 Q1

## Summary

Q1 revenue was CAD 136.8 million against a plan of CAD 137.0 million, a miss of 0.1 percent. Operating expense was CAD 99.8 million, CAD 0.6 million under plan, because hiring in Fraud Operations started later than planned. Pre-tax income was CAD 37.0 million. The quarter was dominated by the Real-Time Rail ramp, one Severity 1 incident on Lynx (see *Payments Incident Review: Lynx Gateway Certificate Expiry*) and the first monthly meeting of the Payments Risk Committee of the year.

## Results and KPIs

| Measure | Q1 actual | Q1 plan |
|---|---|---|
| Revenue | CAD 136.8 million | CAD 137.0 million |
| Operating expense | CAD 99.8 million | CAD 100.4 million |
| Real-Time Rail payments | 27.4 million | 26.0 million |
| Wire straight-through rate | 95.1 percent | 95.0 percent |
| Fraud loss, basis points of payment value | 3.6 | 3.5 |
| Wire fraud review false-positive rate | 23.1 percent | 22.0 percent |

Real-Time Rail volume beat plan by 5.4 percent as two payroll clients went live in December. Wire straight-through processing was held back by repair queues for incoming messages with incomplete beneficiary data, a problem the ISO 20022 programme is addressing.

The false-positive rate on wire fraud review is above the 20 percent or less target set by the Fraud Rules Committee. Fraud Operations attributes it to the old Beacon rule set, which the Fraud Model Refresh replaces.

## Risk and control issues

1. **Lynx Gateway certificate expiry** on 18 December caused a stall of outbound Lynx payments. The review found that the certificate inventory did not cover the gateway's secondary signing certificate.
2. **Fraud loss** of 3.6 basis points exceeded the 3.5 plan, driven by business email compromise attempts on first-time wire beneficiaries.
3. **Sanctions list timeliness.** All list updates were applied inside the required window, but the margin was thin on two occasions in January.

## Business highlights

- Real-Time Rail launched Request for payment to a pilot group of 40 clients.
- The Card Issuing Processing unit completed its annual security assessment under the *Payment Card Data Security Standard* with no major findings.
- Merchant Acquiring onboarded 1,180 merchants, ahead of plan.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add every Lynx Gateway certificate to the managed certificate inventory | Head of Payments Technology | 2026-03-31 |
| Present Beacon rule tuning options to the Fraud Rules Committee | Head of Fraud Operations | 2026-03-31 |
| Report remediation of repair-queue root causes | Head of Wires and High-Value Payments | 2026-04-30 |
| Confirm Request for payment pilot exit criteria | Head of Real-time Products, Payments | 2026-04-15 |
