---
title: "Digital Channel Security and Accessibility Standard"
id: digital-channel-standard
division: digital
classification: internal
doc_type: policy
owner: "Chief Digital Officer"
version: "2.2"
effective: 2026-03-30
review: 2027-03-30
summary: "The standard that sets the security and accessibility requirements every Juniper Bay digital channel must meet, who is responsible and how exceptions are handled."
systems: [gull, webbank, onboard, open-banking, design-system, api-gateway]
policies: [digital-channel-standard, info-security-policy, accessibility-policy, sdlc-standard]
related: [digital-operating-model, design-system-system-overview, osfi-b13-compliance-mapping, accessible-canada-act-compliance-mapping, digital-council-terms-of-reference]
---

# Digital Channel Security and Accessibility Standard

## Purpose and authority

This standard sets the security and accessibility requirements for every digital channel that Juniper Bay offers to clients. It is approved by the Chief Digital Officer and sits beneath the *Information Security Policy*, the *Accessibility Policy* and the *Secure Software Development Standard*. Its regulatory drivers are OSFI Guideline B-13 on technology and cyber risk and the Accessible Canada Act, as mapped in the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping* and the *Accessible Canada Act: Compliance Mapping*.

## Scope

The standard applies to the Gull mobile app, Shorefront online banking, Gangway, the Openwater consent journey, the Spindrift design system and any other client-facing web or mobile experience built by or for the bank. It applies to employees and to third parties who build client interfaces for Juniper Bay.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Chief Digital Officer | Approves the standard; accountable for compliance across the division |
| Heads of Mobile Banking, Online Banking, Digital Onboarding and Identity, Open Banking | Ensure their channels meet the standard and report exceptions |
| Head of Design System and Accessibility | Maintains accessibility requirements and the conformance gate |
| Chief Information Security Officer | Owns the security requirements and tests them independently |
| Digital Product Council | Approves exceptions that exceed three months |
| Operational Risk | Challenges and monitors adherence |

## Security requirements

1. **Authentication.** Client sign-in uses multi-factor authentication provided by Mooring. Step-up authentication is required for high-risk actions such as adding a payee or changing contact details.
2. **Session management.** Sessions expire after inactivity, tokens are short-lived and sessions are invalidated on sign-out and password change.
3. **Data protection.** Data in transit is encrypted; sensitive data is not stored on the device beyond what is necessary; screens showing sensitive data are protected from screen capture where the platform allows.
4. **API access.** All calls to back-end systems go through Causeway, with tokens validated on every request.
5. **Secure development.** Code is scanned for vulnerabilities and secrets before release; third-party libraries are tracked and patched under the *Vulnerability Management Standard*.
6. **Device integrity.** The mobile app checks for compromised devices and responds according to risk.
7. **Logging.** Security-relevant events are sent to Lookout; logs do not contain passwords or full account numbers.
8. **Testing.** Each channel has a penetration test at least once a year and after major changes.

## Accessibility requirements

1. Interfaces conform to the Web Content Accessibility Guidelines at level AA, or the equivalent for mobile.
2. Teams use Spindrift components unless an exception is approved.
3. Every release passes automated accessibility checks; a release with a known high-severity accessibility defect does not proceed.
4. Content is provided in English and French and written in plain language.
5. Where a digital step cannot be made accessible, an equivalent alternative is offered, such as a branch or telephone service.
6. Clients can give accessibility feedback, and it is triaged within two business days.

## Exceptions

An exception is requested by the head of the channel, assessed by Cyber Security or Design System and Accessibility, and recorded with a mitigation and an end date. Exceptions longer than three months need the Digital Product Council's approval.

## Monitoring and reporting

Conformance results, test findings and open exceptions are reported quarterly to the Digital Product Council and, where they involve technology risk, to the Technology and Cyber Risk Committee.

## Review

The standard is reviewed annually and after any significant incident.
