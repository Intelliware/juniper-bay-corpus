---
title: "Verity Operations Runbook"
id: verity-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Digital Onboarding and Identity"
version: "1.9"
effective: 2026-05-04
review: 2027-05-04
summary: "Daily checks, monitoring and alerts, common incidents and fixes, provider escalation and change handling for Verity."
systems: [verity, onboard, kyc-hub]
policies: [incident-mgmt-standard, third-party-risk-policy]
refers_to: [verity-recovery-plan]
related: [verity-system-overview, onboard-runbook, digital-digital-onboarding-and-identity-procedure, kyc-hub-runbook]
---

# Verity Operations Runbook

## Purpose

This runbook is for the Digital Onboarding and Identity on-call engineers. Because Verity is operated by an external provider, much of the work is monitoring and managing the relationship, not fixing the service. Disaster recovery arrangements are in the confidential *Verity Disaster Recovery and Resilience Plan*.

## Daily checks

1. Check the provider status feed and open advisories.
2. Review the automatic verification rate, manual review rate and liveness failure rate for the previous day against the thresholds in the monitoring tool.
3. Review verification latency by step: document capture, liveness, bureau check.
4. Check SDK version adoption in the apps and any version blocked by the provider.
5. Check certificate expiry dates for the integration.

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Synthetic check failing | Provider or network issue | Check the provider feed; open the support bridge |
| Document capture latency high | Provider degradation | Warn Gangway; consider the fast-fail message |
| Liveness failure rate high | Bad SDK version or attack pattern | Compare by app version; notify Fraud Operations if clustered |
| Bureau check failures | Bureau Gateway or provider issue | Check Bureau Gateway status |

## Common incidents and fixes

- **Provider degradation.** Open the support bridge, request an estimate, tell the Head of Digital Onboarding and Identity and prepare the manual fallback. The *Gangway Operations Runbook* describes the entry point banner.
- **Spike in manual reviews.** Check for a new document type or a lighting issue in a particular device; share samples with the provider.
- **SDK incompatibility with an OS release.** Hold the app release and ask the provider for a patched SDK.
- **Suspected spoof attack.** Notify Fraud Operations and the Cyber Security operations centre; capture session identifiers.

## Provider escalation

| Level | Contact | When |
|---|---|---|
| 1 | Provider support desk | Any degradation |
| 2 | Provider duty manager | Outage over 30 minutes |
| 3 | Provider account executive | Repeated incidents or contractual breach |

The Head of Third-Party Risk Management is informed of any Level 3 escalation.

## Change handling

Provider releases are tested in pre-production by Digital Onboarding and Identity before the production cut-over date. Bank-side changes follow the weekday change cycle and need Change Advisory Board approval where they alter the verification flow or thresholds. Changes to assurance thresholds need the approval of the Chief Anti-Money Laundering Officer.
