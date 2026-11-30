---
title: "Internal Audit Report: Wire Approval and Release Controls"
id: internal-audit-report-04
division: corporate
classification: confidential:corporate
doc_type: audit-report
owner: "Chief Auditor"
version: "1.0"
effective: 2026-06-30
summary: "Audit of approval and release controls for outgoing domestic and international wires in the payments hub; rated Satisfactory."
systems: [current, lynx-gateway, swift-gateway, breakwater, audit-mgmt]
products: [domestic-wire, international-wire, lynx-payments]
policies: [internal-audit-charter, payments-risk-policy, fraud-mgmt-policy]
related: [audit-committee-minutes-2026-09, corporate-internal-audit-overview, internal-audit-report-05, corporate-quarterly-review-fy2026-q3]
---

# Internal Audit Report: Wire Approval and Release Controls

## Summary

| Item | Detail |
|---|---|
| Division | Payments (Wires and High-Value Payments) |
| Report date | 2026-06-30 |
| Overall rating | **Satisfactory** |
| Findings | 0 High, 1 Medium, 2 Low |
| Systems | Current, Lynx Gateway, SWIFT Gateway, Breakwater |
| Management owner | President, Juniper Bay Payments |

## Scope and approach

Internal Audit tested the design and operation of approval, release and recall controls for outgoing wires. Scope included dual authorization in Current, sanctions screening hold and release interaction with Breakwater, and transmission through the Lynx Gateway and SWIFT Gateway. Analytics covered 3,640 high-risk wires released between December 2025 and March 2026, selected using the criteria in the *Payments Risk Policy*, and the team walked through the end-of-day cut-off for domestic and international wires. Approval limits themselves are held in the payments division's confidential documents and were not re-assessed.

## Conclusion

Controls operate effectively. The dual authorization rule is enforced by the system and the team reconciles releases to messages sent. The two exceptions arose from a documented emergency procedure that was used outside its intended conditions.

## Findings

| # | Finding | Severity |
|---|---|---|
| 1 | 2 of the 3,640 wires were released without the second approval through the emergency procedure, which the procedure allows only for system outages. | Medium |
| 2 | Recall requests are logged in two places, so ageing is difficult to track. | Low |
| 3 | The wires desk procedure still describes a retired screening interface. | Low |

## Management actions

| Finding | Action | Owner | Due |
|---|---|---|---|
| 1 | Restrict emergency release to a supervisor role with post-event review within one business day | Head of Wires and High-Value Payments | 2026-09-30 |
| 2 | Consolidate recall tracking in Current | Head of Payments Operations | 2026-10-31 |
| 3 | Update the procedure | Head of Wires and High-Value Payments | 2026-08-31 |

Internal Audit will confirm the actions through a data-analytics retest. The Audit Committee of the Board noted the report at its September 2026 meeting.
