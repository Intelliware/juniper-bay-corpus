---
title: "Manual Identity Verification Review Procedure"
id: digital-digital-onboarding-and-identity-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Digital Onboarding and Identity"
version: "2.0"
effective: 2026-06-22
review: 2027-06-22
summary: "How the Digital Onboarding and Identity unit reviews and decides applications held for manual identity verification."
systems: [onboard, verity, kyc-hub]
policies: [kyc-standard]
related: [onboard-runbook, verity-runbook, digital-digital-onboarding-and-identity-overview, kyc-hub-runbook]
---

# Manual Identity Verification Review Procedure

## Purpose

When Verity cannot verify an applicant automatically, Gangway holds the application for manual review. This procedure sets out how reviewers decide, escalate or decline. It applies the *Know Your Client Standard* and the *Enterprise AML/ATF and Sanctions Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Manual review analyst | Reviews evidence and makes a decision within their authority |
| Team lead | Reviews difficult cases, quality checks and second approvals |
| Fraud liaison | Link to Fraud Operations for suspected fraud |
| Head of Digital Onboarding and Identity | Owns the procedure and reports exceptions |

## Steps

1. **Pick up the case** from the queue in Gangway, oldest first. Priority is given to cases where a funded account is waiting.
2. **Review the evidence.** Check the document images, the liveness result, the reason codes from Verity, the bureau match and the application details. Compare the name, date of birth and address across sources.
3. **Decide the review route:**
   - *Clear match with a benign reason* (for example poor lighting): approve, record the reason.
   - *Partial match or unusual document*: request a second document or a video verification appointment.
   - *Indicators of forgery or impersonation*: do not approve; escalate to the fraud liaison.
4. **Contact the applicant** using the contact details in the application, never details supplied in the evidence images. Use the approved templates in English or French.
5. **Re-verify** where a new document or appointment result arrives and record the outcome.
6. **Apply second approval** for any approval where the automatic score was below the manual review band, and for all newcomers verified with a foreign document type not yet in the trusted list.
7. **Complete the decision in Gangway.** Approvals release the application to Mariner KYC and Tidewater account creation. Declines send the approved decline message, which does not disclose detection methods.
8. **Escalate suspicious activity.** Where a reviewer suspects a crime or terrorist financing, the reviewer files an internal report to the Financial Intelligence Unit; they do not tell the applicant.

## Controls

- No analyst approves their own sampled cases; a weekly sample of decisions is reviewed by the team lead.
- Decisions must record the evidence relied on.
- Reason codes and decline wording are fixed and reviewed with Compliance.
- Access to identity images is limited to roles that need it and is logged.

## Records

Decisions, evidence references and communications are retained under the *Records Management and Retention Policy* and are available to Compliance and Internal Audit.
