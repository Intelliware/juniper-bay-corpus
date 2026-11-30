---
title: "Major Incident Management"
id: sop-major-incident-management
division: technology
classification: internal
doc_type: sop
owner: "Head of IT Service Management"
version: "4.2"
effective: 2026-07-06
review: 2027-07-06
summary: "How a major technology incident is declared, run on a bridge, communicated, resolved and reviewed, including the hand-off to cyber incident response."
systems: [service-desk, lookout, notify]
policies: [incident-mgmt-standard, operational-resilience-framework]
refers_to: [service-availability-and-slo, service-availability-and-slo-parameters, sop-cyber-incident-response]
related: [incident-mgmt-standard, technology-it-service-management-procedure, sop-change-advisory-board, sop-batch-monitoring, operational-resilience-framework]
---

# Major Incident Management

## Purpose

This procedure tells the people on the service desk, the on-call teams and the incident managers exactly how to run a major incident: one that stops or seriously degrades a critical service, puts client data at risk or affects a large number of clients or employees. It supports the *Technology and Cyber Incident Management Standard*.

## Scope

All production services recorded in Deckhand, ranked by resilience tier. Security incidents follow the same bridge model until a cyber incident is confirmed, then pass to *Cyber Security Incident Response*. Business continuity invocations that need a site or workforce response use the *Business Continuity and Disaster Recovery Standard*.

## Roles

| Role | Responsibility |
|---|---|
| Service desk agent | Logs, categorises and raises the first alert |
| Incident manager (on-call, IT Service Management) | Declares, owns the bridge and the timeline |
| Technical bridge lead | Directs diagnosis and fixes across teams |
| Communications lead | Updates staff, executives and, through Signal Flag, clients |
| Service owner | Judges business impact; agrees workarounds |
| Chief Information Security Officer or delegate | Joins when a security cause is suspected |
| Problem manager | Opens the problem record and tracks the review |

## Trigger

An alert from monitoring or Lookout, a client or branch report to the service desk, or any employee calling the incident line. Anyone may ask for an incident to be considered major.

## Severity

| Severity | Description |
|---|---|
| 1 | A tier 1 service is down or unusable, client money or data is at risk, or there is wide client or regulatory impact |
| 2 | A tier 1 service is significantly degraded, or a tier 2 service is down |
| 3 and below | Handled as ordinary incidents by the support team |

Severity 1 and 2 are managed as major incidents. When in doubt, declare the higher level and downgrade later.

## Procedure

1. **Log.** The service desk agent opens a Deckhand incident, links it to the affected service and records first-seen time and symptoms.
2. **Raise.** If the symptoms match severity 1 or 2, the agent pages the on-call incident manager and does not wait for diagnosis.
3. **Declare.** The incident manager declares the severity in Deckhand within 11 minutes of the page. Declaration opens the bridge and notifies the service owner, technical leads and communications lead.
4. **Assign roles.** The incident manager names the technical bridge lead and communications lead on the bridge and starts a timeline in Deckhand.
5. **Assess impact.** The service owner states who and what are affected: clients, channels, payments, regulated reports. The incident manager checks against the service's critical operations mapping in Lifeboat.
6. **Mitigate first.** The technical bridge lead prioritises restoring service over finding root cause: fail over, roll back, restart, apply a workaround. A fix that changes production goes through the emergency path in *Change Approval and the Change Advisory Board*.
7. **Communicate on a schedule.** The communications lead sends updates every 30 minutes for severity 1 and every hour for severity 2, even when there is nothing new. Client messages through Signal Flag are approved by the service owner and the Head of Corporate Communications and Brand.
8. **Check for a security cause.** If evidence suggests an attack, the incident manager calls the Chief Information Security Officer's delegate, who decides whether to start cyber incident response. The bridge stays open for service restoration.
9. **Escalate on time.** If severity 1 is unresolved after the escalation points in the Deckhand runbook, the incident manager calls the Chief Operating and Technology Officer's office.
10. **Report externally.** The Chief Information Security Officer decides whether the incident is reportable to OSFI under its incident reporting advisory and informs the Chief Compliance Officer; the privacy office decides about privacy reporting.
11. **Resolve.** The incident manager confirms with the service owner that service is restored and measurements, such as error rates, are back to normal, then closes the bridge and sends a closing notice.
12. **Review.** The problem manager opens a problem record and schedules a post-incident review within five business days. The review is blameless and produces actions with owners and dates.

## Controls

- Every severity 1 or 2 incident has a named incident manager and a timeline in Deckhand.
- Incident records are not closed until the review actions are logged.
- Weekly review of incidents declared late; monthly trend report to the Technology and Cyber Risk Committee.
- Outage minutes are tallied for the service availability measures in the *Service Availability, SLOs and Error Budgets* methodology; objectives and error budgets are in its parameter schedule, not here.

## Exceptions and escalation

If no incident manager answers within the paging window, the service desk pages the deputy, then the Head of IT Service Management. A dispute about severity is settled by the incident manager. If a recovery plan must be invoked, the incident manager consults the system's confidential recovery plan and takes the invocation decision to the service owner and the Chief Operating and Technology Officer's delegate.

## Records

Incident records, timelines, communications and review reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Time to declare; time to first client or staff update; incidents closed with a completed review; repeat incidents within 90 days.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 4.1 | 2026-01-12 | Added Signal Flag approval step | Head of IT Service Management |
| 4.2 | 2026-07-06 | Added hand-off to cyber incident response | Chief Operating and Technology Officer |
