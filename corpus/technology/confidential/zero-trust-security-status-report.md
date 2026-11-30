---
title: "Zero Trust Security: Steering Committee Status Report"
id: "zero-trust-security-status-report"
division: "technology"
classification: "confidential:technology"
doc_type: "programme-status"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-09-26
summary: "Steering committee status for Zero Trust Security as of September 2026: budget, milestones, risks and decisions."
systems: [helm-iam, mooring-idp, lookout, network]
refers_to: [zero-trust-security-charter]
related: [technology-strategy-fy2027, access-control-standard, tech-risk-committee-minutes-2026-09]
---

# Zero Trust Security: Steering Committee Status Report

## Overall status

**Green.** Phase 1 (workforce device posture and conditional access) finished in July. Phase 2 (micro-segmentation and service-to-service authentication) is in planning and on track to start in November 2026.

## Budget

| Item | CAD |
|---|---|
| Approved programme budget (phases 1 and 2) | 96 million |
| Spend to date | 61.7 million |
| Forecast at completion | 95.1 million |
| Phase 2 release approved by the Technology and Cyber Risk Committee | 15.2 million |

## Milestones

| Milestone | Planned | Status |
|---|---|---|
| Device posture checks for all workforce devices | Jul 2026 | Complete |
| Conditional access for all privileged Helm roles | Jul 2026 | Complete |
| Micro-segmentation design for the payments zone | Dec 2026 | On track |
| Service-to-service mutual authentication on Slipway | Jun 2027 | On track |
| Legacy VPN retirement | Oct 2027 | On track |

## Risks and issues

1. Legacy applications that cannot present modern authentication need proxies; 37 have been identified and each carries an owner and a plan.
2. Branch devices on older operating systems cannot complete posture checks; Application Engineering has a replacement plan tied to Teller One refresh.
3. Support load on the service desk rose in July after conditional access went live; ITSM added knowledge articles and an extra shift.

## Adoption and user impact

Conditional access now covers all employee and contractor sign-ins to Helm-managed applications. In the first four weeks after go-live, the service desk saw a measurable rise in lockout and enrolment tickets, concentrated in branches and the contact centres, where shared devices complicate posture checks. The programme worked with IT Service Management on a branch enrolment guide and scheduled enrolment clinics, and ticket volumes returned to baseline by late August. The Chief Information Security Officer has asked that each phase 2 release carry a support readiness check owned by the service desk.

## Decisions needed

- Endorse the proposal to enforce posture checks for contractors in January 2027 rather than waiting for the end of phase 2.
