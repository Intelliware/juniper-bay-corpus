---
title: "Accredited Third-Party Onboarding Procedure"
id: digital-open-banking-consumer-driven-banking-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.1"
effective: 2026-07-13
review: 2027-07-13
summary: "How the Open Banking unit checks and onboards an accredited third party before it can request client data through Openwater."
systems: [open-banking, api-gateway]
policies: [third-party-risk-policy, privacy-policy]
related: [open-banking-runbook, open-banking-system-overview, digital-open-banking-consumer-driven-banking-overview, open-banking-launch-charter]
---

# Accredited Third-Party Onboarding Procedure

## Purpose

Before an accredited third party can request data from Openwater, the bank checks its accreditation, technical readiness and behaviour in a sandbox. This procedure applies to every new party and to a party that changes its application materially. It is not a credit or commercial approval: the bank does not decide whether to accept a party that holds valid accreditation, but it does check that the party is who it says it is and that the integration is safe.

## Roles

| Role | Responsibility |
|---|---|
| Partner onboarding analyst | Runs checks and records evidence |
| Open Banking security engineer | Reviews certificates, authentication and the integration |
| Privacy Office representative | Reviews the party's stated purposes and data categories against the consent screens |
| Head of Open Banking (consumer-driven banking) | Approves activation |
| Third-Party Risk Management | Consulted where the party presents unusual risk |

## Steps

1. **Receive the request** through the external developer portal, including the party's accreditation reference and application details.
2. **Verify accreditation** against the accredited-party registry and record the status, scope and any conditions.
3. **Review the application's purposes and data categories.** The Privacy Office checks that requested data is necessary for the stated purpose and that the consent wording in Gull and Shorefront accurately describes it.
4. **Issue sandbox credentials** and certificates, authorizing the party to the sandbox only.
5. **Run the certification tests:** authentication, consent creation, revocation, data requests of each category, error handling and rate limit behaviour. A party must demonstrate that revocation stops the application receiving data.
6. **Security review** of certificates, token handling and the party's declared security practices.
7. **Agree quotas and service terms** with the party, within the standard quota bands set in Causeway.
8. **Approve activation.** The Head of Open Banking signs the activation record; Enterprise Architecture deploys the production policy through the pipeline.
9. **Monitor the first weeks.** Review error rates, consent volumes and complaints daily for the first two weeks.

## Controls

- No production credentials are issued without a verified accreditation and a passed certification.
- Revocation behaviour is a mandatory test and cannot be waived.
- Activation records, test evidence and registry checks are retained.
- Accreditation status is re-checked on each registry refresh; suspension at the registry suspends data sharing.

## Records

Onboarding evidence, the activation approval and monitoring notes are retained under the *Records Management and Retention Policy*.
