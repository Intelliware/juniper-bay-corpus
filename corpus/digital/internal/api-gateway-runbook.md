---
title: "Causeway Operations Runbook"
id: api-gateway-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Enterprise Architecture"
version: "2.2"
effective: 2026-08-03
review: 2027-08-03
summary: "Daily checks, monitoring and alerts, peak-day controls, common incidents and fixes, escalation and change windows for Causeway."
systems: [api-gateway, esb, mooring-idp, devops]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [api-gateway-recovery-plan]
related: [api-gateway-system-overview, gull-runbook, webbank-runbook, open-banking-runbook]
---

# Causeway Operations Runbook

## Purpose

This runbook is for Enterprise Architecture's gateway engineers and the operations centres. It describes how to operate Causeway day to day, with the controls introduced after the June 2026 rate limit incident. Recovery arrangements are in the confidential *Causeway Disaster Recovery and Resilience Plan*.

## Daily checks

1. Review the gateway dashboard: request rate, error rate by API and upstream, p95 latency and rejection rate by policy.
2. Check certificate expiry for the gateway, partner mutual TLS and the signing keys it uses to validate tokens.
3. Review pipeline status: any pending or failed policy deployments and any drift between Git and the running configuration.
4. Review the calendar of peak days (payday, month end, tax season) and confirm the change blocks are in place.
5. Check the developer portal for onboarding requests waiting more than two business days.

## Peak-day controls

On payday and the business day before, no production policy change may be deployed except an approved emergency change. The gateway team runs a pre-peak check at 07:00 Eastern: capacity headroom in both regions, rate limit values against the approved baseline, and the priority shedding policies enabled for low-priority traffic.

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Rejection rate above baseline | Rate limit or quota problem | Compare active policy with the approved baseline; roll back the last change |
| Upstream error rate high | Slipway, Mooring or a service is degraded | Check the upstream runbook; consider priority shedding |
| p95 latency high | Capacity or upstream slowness | Check regional capacity |
| Certificate expiring | Expiry inside 14 days | Raise a change; renew through the standard process |
| Config drift | Running configuration differs from Git | Redeploy from Git; investigate manual edits |

## Common incidents and fixes

- **Account list fails for a share of clients.** First check policy changes in the last day; then upstream health. The June 2026 incident was a wrong quota value.
- **Partner receives 429 responses.** Check the partner's agreed quota; temporary changes need Enterprise Architecture approval.
- **Token validation failures.** Check the Mooring status and the signing key cache; coordinate with the Mooring team.
- **Region imbalance.** Check the global load balancer health checks and drain the unhealthy region if necessary.

## Escalation

Gateway on-call engineer, Head of Enterprise Architecture, then the incident manager for Severity 1 or 2. Because the gateway affects every channel, an incident is communicated simultaneously to the Heads of Mobile Banking, Online Banking and Open Banking.

## Change windows

Normal changes follow the weekly Change Advisory Board cycle and are deployed weekday mornings outside peak days. Infrastructure changes use the Sunday early morning window. Emergency changes need incident manager approval.
