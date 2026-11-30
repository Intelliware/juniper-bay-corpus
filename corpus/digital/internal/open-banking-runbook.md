---
title: "Openwater Operations Runbook"
id: open-banking-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.3"
effective: 2026-09-14
review: 2027-09-14
summary: "Daily checks, monitoring and alerts, common incidents and fixes, consent handling, escalation and change windows for Openwater."
systems: [open-banking, api-gateway, mooring-idp]
policies: [incident-mgmt-standard, privacy-policy]
refers_to: [open-banking-recovery-plan]
related: [open-banking-system-overview, api-gateway-runbook, digital-open-banking-consumer-driven-banking-procedure, open-banking-launch-charter]
---

# Openwater Operations Runbook

## Purpose

This runbook is for the Open Banking on-call engineers and operations analysts. It describes how Openwater is operated during the pilot and, as written, at launch. Disaster recovery arrangements are in the confidential *Openwater Disaster Recovery and Resilience Plan*.

## Daily checks

1. Review the consent dashboard: new consents, revocations, expiries and failures in the last 24 hours.
2. Run the reconciliation between the consent ledger and the audit export and confirm zero discrepancies.
3. Check the accredited-party registry cache age and the last successful refresh.
4. Review partner API error rates and the quota use by partner.
5. Check that data sharing is enabled at Causeway; the pilot suspension switch should be off.

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Reconciliation discrepancy | Consent state differs between ledger and audit | Treat as an incident; suspend sharing for the consent and notify the Privacy Office |
| Revocation latency high | Revocation not enforced quickly | Check the consent queue and run the replay procedure |
| Registry cache stale | Accreditation data too old | Refresh; suspend onboarding of new parties if it cannot refresh |
| Partner error rate high | Partner misusing or an Openwater fault | Check Causeway logs and contact the partner |

## Consent handling rules

- A revocation takes effect immediately for new requests and for requests in flight.
- Data is never shared for a consent that is expired, revoked or unconfirmed.
- Any doubt about the consent state means data sharing for that consent is suspended and escalated.
- Complaints about data sharing go to the Open Banking operations team and to Consumer Protection and Complaints Oversight.

## Common incidents and fixes

- **Revocations not honoured.** Suspend sharing at Causeway, run the reconciliation, then work with the Head of Open Banking. This was the issue in the August 2026 pilot incident.
- **Partner cannot obtain a token.** Check accreditation status and certificates; confirm that Causeway is routing.
- **Consent journey broken in the app.** Check Mooring and the feature flag for the consent screen.

## Escalation

On-call engineer, Head of Open Banking (consumer-driven banking), then the incident manager. Any suspected consent breach is also reported to the Chief Privacy Officer the same day.

## Change windows

Changes to consent logic follow the Change Advisory Board's weekly cycle and need Privacy Office review. Other releases go on weekdays outside Causeway peak days. Emergency changes need incident manager approval.
