---
title: "Cloud Account Provisioning and Guardrails"
id: sop-cloud-account-provisioning
division: technology
classification: internal
doc_type: sop
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-04-06
review: 2027-04-06
summary: "How a team gets a cloud account in the Skyward landing zone, with mandatory guardrails, identity, cost tagging and decommissioning."
systems: [cloud-platform, helm-iam]
policies: [cloud-standard, access-control-standard]
refers_to: [cloud-cost-chargeback, cloud-cost-chargeback-parameters]
related: [cloud-standard, technology-infrastructure-and-cloud-procedure, cloud-platform-system-overview, sop-privileged-access-review, sdlc-standard]
---

# Cloud Account Provisioning and Guardrails

## Purpose

This procedure describes how a delivery team obtains an account in Skyward, the bank's public-cloud landing zone in two Canadian regions, and what is built into it. The aim is to get teams working in days, not weeks, without giving up the controls in the *Cloud Security and Adoption Standard*.

## Scope

All new accounts, subscriptions and projects with the public-cloud provider, whether for production, testing or experiments. Direct use of cloud services outside Skyward is not permitted. Private-cloud capacity on Drydock is requested through the infrastructure catalogue in Deckhand.

## Roles

| Role | Responsibility |
|---|---|
| Requesting team lead | Applies for the account; accountable for its use |
| Application owner | Confirms the application's data classification and resilience tier |
| Cloud platform engineer | Provisions the account from the blueprint |
| Cloud architect | Reviews designs outside the standard patterns |
| Cyber security reviewer | Reviews accounts holding confidential or client data |
| Finance business partner | Confirms the cost centre |
| Account owner | Named person responsible for the account's life |

## Trigger

A team needs a place to build or run a workload. Requests are made through the cloud catalogue in Deckhand.

## Procedure

1. **Apply.** The team lead submits the request with the application name, owner, data classification under the *Data Classification and Handling Standard*, environment, cost centre and tier.
2. **Check design fit.** The cloud architect confirms that the intended pattern is in the approved list, or sends it to the Architecture Review Board.
3. **Review security.** For workloads with confidential data or internet exposure the cyber security reviewer approves the design and notes conditions, such as customer-managed keys.
4. **Confirm the budget.** The finance business partner confirms the cost centre so spend is charged back as described in the *Cloud and Infrastructure Cost Chargeback* methodology. Rates and allocation parameters are in its parameter schedule.
5. **Build the account.** The cloud platform engineer creates the account from the blueprint, in the right organisation unit and region. The blueprint installs the guardrails: no public storage by default, encryption on, logging to the central archive, approved regions only and network paths through the bank's inspection points.
6. **Apply tags.** Mandatory tags for owner, application, cost centre, data classification and environment are applied, and untagged resources are flagged.
7. **Connect identity.** Access is through Helm single sign-on with roles mapped to the team. There are no local users. Privileged roles follow *Privileged Access Request and Quarterly Recertification*.
8. **Enable monitoring.** Security and cost alerts are connected to the security operations centre and to the owner. Budget thresholds notify the account owner.
9. **Hand over.** The engineer sends a handover note with the guardrails, support model and how to request exceptions. The account owner acknowledges it in Deckhand.
10. **Monitor drift.** Skyward checks accounts against the guardrails continuously. Breaches are ticketed to the account owner with a due date set by their severity.
11. **Review annually.** The account owner recertifies the account's need, owner and data classification each year.
12. **Decommission.** When no longer needed, the owner requests closure. The engineer confirms data is archived or deleted, deletes resources, removes access and closes the account, which the finance partner then removes from chargeback.

## Controls

- Guardrails are enforced by policy in the platform, not by team practice; changes to them follow change control.
- No account is created without a named owner and cost centre.
- Cyber security reviews accounts with confidential data before production use.
- Quarterly report of accounts without an owner confirmation, untagged spend and open guardrail breaches.

## Exceptions and escalation

A team that needs to depart from a guardrail asks through Deckhand. The Head of Cyber Security approves security exceptions, with an expiry; the Head of Infrastructure and Cloud approves operational exceptions. An account found outside Skyward is reported to the Chief Information Security Officer and brought into the landing zone or closed.

## Records

Requests, approvals, design reviews and handover notes are retained in Deckhand under the *Records Management and Retention Policy*.

## Service levels and measures

Time from complete request to usable account; accounts with complete tags; guardrail breaches open past due; accounts recertified on time.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-04-07 | Added drift monitoring | Head of Infrastructure and Cloud |
| 2.2 | 2026-04-06 | Added annual recertification | Chief Operating and Technology Officer |
