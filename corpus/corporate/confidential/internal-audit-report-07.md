---
title: "Internal Audit Report: Privileged Access Management"
id: internal-audit-report-07
division: corporate
classification: confidential:corporate
doc_type: audit-report
owner: "Chief Auditor"
version: "1.0"
effective: 2026-06-17
summary: "Audit of privileged access to critical platforms, including recertification, vaulting and monitoring; rated Needs Improvement."
systems: [helm-iam, mainframe, lookout, audit-mgmt]
policies: [internal-audit-charter, access-control-standard, info-security-policy]
related: [audit-committee-minutes-2026-05, audit-committee-minutes-2026-09, corporate-internal-audit-overview, integrity-security]
---

# Internal Audit Report: Privileged Access Management

## Summary

| Item | Detail |
|---|---|
| Division | Technology and Operations (Cyber Security; Infrastructure and Cloud) |
| Report date | 2026-06-17 |
| Overall rating | **Needs Improvement** |
| Findings | 1 High, 3 Medium, 0 Low |
| Systems | Helm, the Bedrock mainframe environment, Drydock, Lookout |
| Management owner | Chief Operating and Technology Officer |

## Scope and approach

Internal Audit assessed whether privileged access to critical infrastructure is approved, recertified, vaulted and monitored in line with the Access Control Standard and the Information Security Policy. The audit covered administrator accounts on the mainframe, the private cloud and the public-cloud landing zone, break-glass access, and monitoring in Lookout. Analytics compared the full population of privileged accounts in Helm to recertification records, and the team reviewed 30 privileged sessions.

## Conclusion

Controls for new access are effective. Recertification of existing privileged accounts, however, has slipped across several platforms, and monitoring of service accounts is limited.

## Findings

| # | Finding | Severity |
|---|---|---|
| 1 | 93 privileged accounts had not been recertified within the required cycle; some had been extended twice. | High |
| 2 | Service account owners were not recorded for a subset of accounts. | Medium |
| 3 | Break-glass sessions were reviewed late in two cases. | Medium |
| 4 | Lookout rules did not cover one administrative console. | Medium |

## Management actions

| Finding | Action | Owner | Due |
|---|---|---|---|
| 1 | Recertify or remove all overdue accounts, with a recovery plan | Head of Cyber Security | 2026-08-31 |
| 2 | Assign owners and enforce owner field in Helm | Head of Infrastructure and Cloud | 2026-09-30 |
| 3 | Review break-glass sessions within one business day | Head of Cyber Security | 2026-07-31 |
| 4 | Extend monitoring rules to the console | Head of Cyber Security | 2026-08-31 |

The Audit Committee of the Board asked that further extensions of the finding 1 action be refused without a recovery plan; the plan was provided and Internal Audit will validate closure with a fresh extract from Helm.
