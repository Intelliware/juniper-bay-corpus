---
title: "Shorefront Disaster Recovery and Resilience Plan"
id: webbank-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Online Banking"
version: "2.0"
effective: 2026-03-16
review: 2027-03-16
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for the Shorefront online banking application."
systems: [webbank]
policies: [bcm-standard, operational-resilience-framework]
related: [webbank-system-overview, webbank-runbook, api-gateway-recovery-plan, gull-recovery-plan, mooring-idp-recovery-plan]
---

# Shorefront Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Shorefront, the online banking web application for personal clients, is recovered after the loss of its production environment or a cloud region. It covers the web front end, the session service, the content and static asset delivery, and the statement and document viewer. It is a **confidential** document, held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*, so that the *Shorefront System Overview* and *Shorefront Operations Runbook* can remain internal.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Shorefront RTO (recovery time objective) | 57 minutes |
| Shorefront RPO (recovery point objective) | 23 seconds |

The RTO is measured from declaration to the point at which a client can sign in, see accounts and pay a bill. The RPO is the maximum loss of saved payee changes, preferences and draft transfers.

## Recovery design

Shorefront runs in two Canadian regions of the public cloud provider. The primary region serves all traffic and the second region runs a warm standby at reduced capacity, which is scaled up on declaration. This is a deliberate difference from Gull: web traffic peaks are lower and more predictable, and the warm standby saves a material share of the platform run cost. Data replication to the standby is asynchronous, and the replication lag alarm is set well inside the RPO.

Traffic moves to the standby through a DNS and traffic manager change. The change is documented and scripted but still requires two approvals from the technology resilience on-call and the Head of Online Banking, which adds time.

## Dependencies

- Causeway, the API gateway used for every account and payment call
- Mooring for authentication and session validation
- Tidewater and the payments hub through Causeway
- Wavelength for personalized content, which is switched off during recovery
- The content delivery network configuration, owned by Cyber Security and Infrastructure and Cloud

## Recovery sequence

1. The incident manager declares the disaster.
2. Technology Resilience scales the warm standby to full capacity.
3. Replication is stopped and the standby promoted; lag at the moment of cutover is recorded for the RPO evidence.
4. DNS and traffic manager changes are approved and executed.
5. Online Banking runs the synthetic sign-in, account and bill payment journeys.
6. The service desk announces restoration.

## Last recovery test

On 15 August 2026 the team failed over to the standby region. Recovery took 68 minutes, which missed the objective (68 minutes against 57 minutes). Standby scale-out took longer than modelled because of a capacity quota in the second region, and the DNS approval step waited 9 minutes for the second approver.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Raise the standby region capacity quota and pre-reserve compute | Head of Infrastructure and Cloud | 2026-11-27 |
| Allow the incident manager to approve the cutover as the second approver | Head of Online Banking | 2026-12-11 |
| Re-test after both fixes | Head of Online Banking | 2027-01-23 |

The shortfall was reported to the *Digital Product Council* and the Operational Risk Committee as an accepted risk until the re-test.
