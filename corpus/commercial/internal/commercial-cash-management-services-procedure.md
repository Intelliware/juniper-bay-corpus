---
title: "Portside Client Onboarding and Entitlements Set-Up Procedure"
id: commercial-cash-management-services-procedure
division: commercial
classification: internal
doc_type: procedure
owner: "Head of Cash Management Services"
version: "3.1"
effective: 2026-03-23
review: 2027-03-24
summary: "Step-by-step procedure: Portside Client Onboarding and Entitlements Set-Up Procedure."
systems: [portside, mooring-idp, beacon, breakwater, current]
products: [cash-management]
policies: [access-control-standard, kyc-standard, fraud-mgmt-policy]
refers_to: [cash-management-pricing-and-parameters]
related: [commercial-cash-management-services-overview, cash-management-operating-guide, cash-management-pricing-and-parameters, cash-management-portal-replatform-charter]
---

# Portside Client Onboarding and Entitlements Set-Up Procedure

## Purpose

To onboard a new cash management client on Portside safely: verify the client, configure entitlements and controls, and prove the set-up before payments are live.

## Scope

Applies to new Portside clients and to major changes in entitlements or payment services for existing clients.

## Roles

- Relationship manager or cash management specialist: sells the service and captures requirements
- Implementation specialist: configures Portside
- Fraud Operations analyst: reviews expected payment profiles
- Client Support: provides training and first-line service

## Procedure

1. The seller submits the signed cash management agreement and the entitlement forms through the implementation queue.
2. The implementation specialist confirms the client identity record and the authority of each signatory under the Know Your Client Standard.
3. Each user completes identity verification and enrols in Mooring strong authentication.
4. The specialist creates the client, accounts and users in Portside and assigns roles; payments and payroll require dual approval.
5. Origination limits and intraday exposure are set as described in *Cash Management Services: Pricing and Risk Parameters*; any increase beyond the standard needs credit and fraud approval.
6. Positive pay and payee sanctions screening rules are set; the client sends a test file and a test payment.
7. The Fraud Operations analyst reviews the expected profile and loads it into Beacon.
8. Client Support trains the users and the specialist confirms go-live; the client receives a welcome summary.

## Controls

- Entitlement changes are verified by callback to a known contact before they are made
- No payment right is granted to a user who has not completed authentication enrolment
- Evidence of the test payment is retained
- Quarterly review of high-limit clients by the unit risk team

## Records

Forms, test evidence and approvals are stored with the client record in Portside and Lighthouse.

## Exceptions and escalation

Any step that cannot be completed as written is escalated to the Head of Cash Management Services the same business day. Exceptions to policy are never approved by the person who requested them. Repeated exceptions of the same kind are reported in the quarterly business review and reviewed by the Commercial Credit Forum where they concern credit.
