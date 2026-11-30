---
title: "Privileged Access Request and Quarterly Recertification"
id: sop-privileged-access-review
division: technology
classification: internal
doc_type: sop
owner: "Head of Cyber Security"
version: "2.8"
effective: 2026-02-09
review: 2027-02-09
summary: "How privileged access is requested, approved, time-limited and monitored in Helm, and how every privileged entitlement is recertified each quarter."
systems: [helm-iam]
policies: [access-control-standard, info-security-policy]
refers_to: [access-control-standard]
related: [access-control-standard, technology-cyber-security-procedure, sop-employee-exit, sop-new-hire-onboarding, zero-trust-security-charter]
---

# Privileged Access Request and Quarterly Recertification

## Purpose

Privileged access lets a person change systems, data or security settings far beyond an ordinary user. This procedure keeps it rare, approved, time-limited and watched. It applies the *Access Control Standard* to administrators, database owners, cloud operators, developers with production rights and service and break-glass accounts.

## Scope

All privileged entitlements in Helm, including those on Drydock, Skyward, the mainframe, databases, network devices and security tooling. Ordinary role access follows the access request process in *New Hire Onboarding* and the standard.

## Roles

| Role | Responsibility |
|---|---|
| Requester | Asks for the entitlement and states the task and duration |
| Line manager | Confirms the business need |
| Access owner (system owner) | Approves the entitlement for their system |
| Privileged access administrator (Identity team) | Grants and removes entitlements; manages the vault |
| Access governance analyst (Cyber Security) | Runs the quarterly campaign; reports exceptions |
| Certifier | Manager or system owner who reviews entitlements |
| Head of Cyber Security | Owns the process; decides on disputes |

## Trigger and frequency

A request by an employee or contractor in Helm, a role change, and a certification campaign in the first month of each quarter. Break-glass use triggers a same-day review.

## Procedure: request and grant

1. **Request.** The requester selects the privileged role in Helm, states the task, the systems and the period needed, and links the Deckhand change or incident that justifies it.
2. **Check eligibility.** Helm checks that the requester has completed privileged user training and is in a screening tier that allows privileged access, under the *Background Screening Standard*.
3. **Approve.** The line manager and then the access owner approve. A requester cannot approve their own request, and nobody approves a request from a person they report to.
4. **Grant just in time.** For production systems the privileged access administrator grants a time-limited elevation through the vault. Standing privileged access is granted only for named service roles, with the Head of Cyber Security's agreement.
5. **Record the session.** Privileged sessions are recorded. The vault issues a one-time credential which is rotated after use.
6. **Expire.** Elevation ends automatically at the end of the approved time. A longer need requires a new request.
7. **Review break-glass use.** Each use of a break-glass account is reviewed by the access governance analyst within one business day against the incident or change that justified it. Unjustified use goes to the Head of Cyber Security.

## Procedure: quarterly recertification

8. **Launch.** In the first ten business days of each quarter the access governance analyst launches the campaign in Helm, with each certifier's list of privileged entitlements.
9. **Review.** Each certifier confirms or removes every entitlement within fifteen business days, checking the person still needs it, their role and their last use.
10. **Chase.** The analyst reminds certifiers at the midpoint and escalates to their division head at the deadline.
11. **Revoke.** Entitlements not certified by the deadline are removed by Helm automatically. The access owner can restore them with a new request.
12. **Reconcile.** The analyst compares entitlements in target systems with those in Helm and investigates differences, such as accounts created directly in a system.
13. **Report.** The analyst reports completion, revocations and discrepancies to the Head of Cyber Security and the Technology and Cyber Risk Committee.

## Controls

- Segregation of duties rules in Helm block toxic combinations, such as developer and production deployer.
- Joiners, movers and leavers remove privileged access automatically when Crewlist changes the person's role or status.
- Service and shared accounts have a named owner, reviewed in each campaign.
- Internal Audit tests the campaign annually.

## Exceptions and escalation

An emergency need for privileged access outside Helm, for example during a major incident, is approved by the incident manager, recorded in the incident timeline and put into Helm within one business day. A certifier who has not completed the campaign twice in a row is reported to the division head and the Chief Information Security Officer. Orphaned accounts are disabled at once and investigated.

## Records

Requests, approvals, session recordings and campaign results are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Percentage of campaigns completed on time; entitlements revoked at the deadline; break-glass uses reviewed in one business day; privileged accounts with no named owner (target zero).

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.7 | 2025-02-10 | Added automatic revocation | Head of Cyber Security |
| 2.8 | 2026-02-09 | Added reconciliation to target systems | Chief Information Security Officer |
