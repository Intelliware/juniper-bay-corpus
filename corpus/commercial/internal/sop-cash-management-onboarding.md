---
title: "Cash Management Service Onboarding"
id: sop-cash-management-onboarding
division: commercial
classification: internal
doc_type: sop
owner: "Head of Cash Management Services"
version: "2.0"
effective: 2026-07-06
review: 2027-07-06
summary: "How a new cash management client is set up in Portside: agreements, administrators, entitlements, payment limits, tokens and testing before go-live."
systems: [portside, helm-iam, kyc-hub]
policies: [aml-atf-policy, kyc-standard]
refers_to: [cash-management-operating-guide]
related: [commercial-cash-management-services-procedure, sop-account-analysis-billing, cash-management-pricing-and-parameters, kyc-standard]
---

# Cash Management Service Onboarding

## Purpose

Moving money for a business is a high-risk service, so a client must be properly identified, the right people given the right powers and every payment channel tested before it goes live. This procedure covers that journey from a signed service agreement to the first live payment.

## Scope

New business clients and existing clients adding services (payments, payroll files, positive pay, account reporting) delivered through Portside. Merchant acquiring has its own onboarding.

## Roles

| Role | Responsibility |
|---|---|
| Relationship Manager | Sells the services, collects the signed agreement |
| Implementation Specialist | Configures the client in Portside, runs testing and training |
| Client Administrator (client's own) | Manages the client's users within agreed limits |
| KYC Analyst | Confirms the client record in Mariner KYC is complete and current |
| Treasury Risk Officer | Approves payment limits and intraday credit exposure |
| Head of Cash Management Services | Approves exceptions |

## Trigger and frequency

Receipt of the signed Cash Management Services Agreement and service schedules. Each onboarding is a project tracked in Portside Implementation with a target completion date agreed with the client.

## Before you start

A current Mariner KYC record with beneficial ownership, a resolution naming signing authorities, the client's account list and the chosen services.

## Procedure

1. **Check the agreement.** The Implementation Specialist confirms the agreement and schedules are signed by authorised signers and match the resolution on file. Missing items are returned to the Relationship Manager.
2. **Confirm client due diligence.** The KYC Analyst checks Mariner KYC for a complete record, an up-to-date risk rating, a clear sanctions screen and a verified identity for each named administrator. Onboarding stops if the record is incomplete.
3. **Create the client profile.** The Specialist creates the client in Portside, links accounts, and sets the services and entitlements per account.
4. **Set payment limits.** The Specialist proposes per-payment, per-day and per-service limits from the client's expected activity. The Treasury Risk Officer approves limits within the authority in the *Cash Management Services: Pricing and Risk Parameters*; larger limits go to the Head of Cash Management Services.
5. **Set up administrators.** The client names Client Administrators who are verified in person or by an approved remote method. The Specialist assigns them in Portside; they, not the bank, create and manage the client's other users.
6. **Dual control.** The profile is set so that payments above the dual approval threshold shown in the agreement need two client approvers. Positive pay and payee verification are switched on where bought.
7. **Issue credentials.** The Specialist issues authentication tokens or enrols users in strong multi-factor authentication through Mooring. Initial credentials are delivered separately from activation codes.
8. **Staff access.** Any bank staff access to the client's profile is requested through Helm and restricted to the support team.
9. **Test.** The Specialist runs end-to-end tests with the client: a test file load, a payment approval workflow and a positive pay file. Each test is recorded with outcome and date. The client signs an acceptance form.
10. **Train.** The client's administrators receive training on the portal, limits and fraud awareness, including how to report a suspected compromise.
11. **Go live.** The Specialist activates services in Portside after a second Specialist confirms the checklist. The Relationship Manager contacts the client within the first week.

## Controls

- Portside will not activate a service without a complete checklist, approved limits and a KYC clear flag.
- Maker-checker on the profile: the Specialist who configures it cannot approve activation.
- Quarterly entitlement certification: Relationship Managers confirm active clients' administrators and limits.
- Failed identity verification of an administrator stops onboarding.

## Exceptions and escalation

Requests for limits above the approved level, same-day activation or deviations from dual control are escalated to the Head of Cash Management Services and, where fraud risk is raised, to Fraud Operations. Suspicion that an identity is false is reported under the *Enterprise AML/ATF and Sanctions Policy*.

## Records

Agreements, resolutions, test evidence, acceptance forms and approvals are retained in Portside Implementation and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Median days from signed agreement to go-live; percentage of onboardings tested before activation (target all); first-month support tickets per client.

## Related documents

*Cash Management Services: Staff Operating Guide*; *Cash Management Services: Unit Overview*; *Know Your Client Standard*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-07-07 | Added training step | Head of Cash Management Services |
| 2.0 | 2026-07-06 | Second Specialist confirmation | Head of Cash Management Services |
