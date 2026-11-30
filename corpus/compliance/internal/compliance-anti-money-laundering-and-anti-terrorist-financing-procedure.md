---
title: "Periodic KYC Review and Client Risk Rating Procedure"
id: compliance-anti-money-laundering-and-anti-terrorist-financing-procedure
division: compliance
classification: internal
doc_type: procedure
owner: "Head of Anti-Money Laundering and Anti-Terrorist Financing"
version: "2.0"
effective: 2026-06-01
review: 2027-06-01
summary: "How periodic KYC reviews and client risk ratings are scheduled, completed, escalated and evidenced in Mariner KYC."
systems: [kyc-hub, undertow, lighthouse, verity]
policies: [kyc-standard, aml-atf-policy]
related: [compliance-anti-money-laundering-and-anti-terrorist-financing-overview, kyc-standard, aml-atf-policy-limits-schedule, pcmltfa-compliance-mapping]
---

# Periodic KYC Review and Client Risk Rating Procedure

## Purpose and scope

This procedure explains how first-line teams and the AML/ATF unit keep client due diligence records current. It applies to every client of Juniper Bay Bank, Juniper Bay Wealth, Juniper Bay Payments and the other entities that hold KYC records in Mariner KYC, and implements the *Know Your Client Standard*.

## Review cycle

Reviews are scheduled from the client's risk rating: every three years for low, every two years for medium and every year for high. Mariner KYC creates a review task 60 days before the due date and assigns it to the relationship owner's queue. Triggers outside the cycle include a monitoring alert that changes the client profile, a change in beneficial ownership, adverse media and a transfer into a higher-risk product.

## Steps

1. **Receive the task.** The relationship owner (branch staff, advisor or commercial banker) opens the review in Mariner KYC and confirms the client is still active.
2. **Refresh information.** Confirm identification is valid, re-confirm the purpose and intended nature of the relationship, occupation or business, source of funds where required, and, for entities, beneficial ownership and control.
3. **Screen.** Run the sanctions and politically exposed person checks. Any possible match is passed to Sanctions and Payments Compliance through Breakwater and is not decided by the relationship owner.
4. **Re-rate.** Mariner KYC calculates a score from client, product, channel and geography factors. The relationship owner may propose an override with reasons; overrides are approved by the AML Lead of the entity.
5. **Approve.** Low and medium ratings are approved by the relationship owner's manager. High-risk ratings need senior approval at the level set in the delegated authorities schedule and enhanced due diligence.
6. **Close or escalate.** If the client cannot be re-verified, the account is restricted according to the standard and the case is referred to the AML Lead. Unusual activity discovered during the review is reported to the AML Lead through an internal unusual activity report. Staff do not tell the client.
7. **Evidence.** Documents are attached and the review closed in Mariner KYC. The system stamps the next review date.

## Controls

- The AML Quality Assurance team samples closed reviews monthly and reports error rates to the AML/ATF Oversight Committee.
- Deferrals of a review are only available within the limits and authorities set in the confidential schedule.
- Overdue reviews are reported to Heads of business each month.

## Records

Identity verification records, risk ratings and internal reports are kept for at least seven years after the relationship ends, under the *Records Management and Retention Policy*.
