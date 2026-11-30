---
title: "Digital Identity and Passkeys: Programme Charter"
id: digital-identity-and-passkeys-charter
division: digital
classification: internal
doc_type: programme-charter
owner: "Chief Digital Officer"
version: "1.1"
effective: 2026-03-02
review: 2027-03-02
summary: "Programme charter for Digital Identity and Passkeys: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [verity, mooring-idp, gull, webbank, onboard, kyc-hub]
policies: [access-control-standard, kyc-standard]
refers_to: [digital-identity-and-passkeys-status-report]
related: [verity-system-overview, onboard-system-overview, mobile-app-platform-rebuild-charter, digital-digital-onboarding-and-identity-overview]
---

# Digital Identity and Passkeys: Programme Charter

## Problem and purpose

Clients sign in today with a password and a one-time code sent by text message, and new clients prove who they are with identity documents checked by an external provider. Passwords and text codes are the targets of phishing and account takeover, and the provider is a single point of dependency for account opening. The Digital Identity and Passkeys programme moves clients to stronger, simpler sign-in with passkeys, strengthens identity verification and reduces concentration on one provider.

## Objectives

1. Introduce passkey sign-in in Gull and Shorefront through Mooring.
2. Reduce use of text message codes for low-risk actions once passkey enrolment is sufficient.
3. Provide a safe recovery journey for clients who lose their device.
4. Strengthen identity verification for credential recovery using Verity and device signals.
5. Select and onboard a second identity verification provider to reduce concentration.
6. Make sign-in faster and more accessible for all clients.

## Scope

**In scope:** passkey enrolment and sign-in for personal clients; device management; the recovery journey and contact-centre scripts; the second provider assessment and integration; changes to Gangway and Verity integration; communication to clients.

**Out of scope for FY2027:** business banking clients; changes to the authentication of branch and contact-centre staff, which sits with Technology; biometric templates held by the bank.

## Milestones

| Milestone | Planned |
|---|---|
| Staff proof of concept | January 2026 |
| Mooring passkey service ready | June 2026 |
| Early adopter release | October 2026 |
| Recovery journey design approved | November 2026 |
| Second identity provider selected | December 2026 |
| General availability for personal clients | June 2027 |

Budget and current status are reported in the confidential *Digital Identity and Passkeys: Steering Committee Status Report*.

## Governance

The programme is sponsored by the Chief Digital Officer, with the Chief Information Security Officer as approver of the recovery design. A steering committee meets monthly and reports to the Digital Product Council. The Privacy Office reviews the handling of biometric and device data, and Third-Party Risk Management oversees the second provider.

## Dependencies

- **Mooring** hosts the passkey service and sign-in.
- **Verity** and the second provider supply identity verification.
- **Gull** and **Shorefront** deliver the client journeys; the biometric module is shared with the *Mobile App Platform Rebuild*.
- **Gangway** and **Mariner KYC** for new client identity.
- The Contact Centre for recovery support.

## Risks

| Risk | Response |
|---|---|
| Clients who lose a device cannot recover safely | Recovery journey, contact-centre scripts and identity checks |
| Dependence on the rebuild for biometrics | Joint plan; Shorefront proceeds independently |
| Provider concentration | Second provider selection |
| Phishing of recovery flows | Cyber Security review and monitoring |
| Accessibility of new sign-in flows | Testing with assistive technologies before release |
