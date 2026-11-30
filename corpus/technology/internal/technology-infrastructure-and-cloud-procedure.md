---
title: "Public Cloud Account Provisioning Procedure"
id: "technology-infrastructure-and-cloud-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-04-27
review: 2027-04-27
summary: "How a new public cloud account is requested, approved, created in the Skyward landing zone and handed to its owner."
systems: [cloud-platform, helm-iam, lookout]
policies: [cloud-standard]
related: [cloud-standard, technology-infrastructure-and-cloud-overview, cloud-migration-wave-3-charter, arb-terms-of-reference]
---

# Public Cloud Account Provisioning Procedure

## Purpose

To create public cloud accounts only through the Skyward landing zone, with security guardrails in place from the first day, and with clear ownership, data classification and cost accountability.

## Scope

Any request for a new account, project or subscription in the public cloud used by Juniper Bay. Accounts outside the landing zone are not permitted under the *Cloud Security and Adoption Standard*.

## Roles

- **Requester:** an application owner or engineering lead.
- **Business owner:** an executive accountable for the workload.
- **Cloud Platform team:** creates and configures accounts.
- **Cyber Security:** reviews security-relevant requests.
- **Architecture Review Board:** approves designs that need it.

## Steps

1. **Request.** The requester raises a Deckhand request stating the workload, resilience tier, data classification, region, business owner, cost centre and expected end date for any non-production account.
2. **Validate.** Cloud Platform checks the request is complete. Workloads of tier 1 or 2, or holding Confidential – Client data, require ARB approval of the design, including the region distribution check.
3. **Approve.** The business owner and the cost-centre owner approve in Deckhand. Cyber Security approves when the data is Confidential – Client or the account will have internet exposure.
4. **Create.** The account is created from the landing zone template through the pipeline, which applies baseline networking, logging to Lookout, encryption defaults, mandatory tags and policy guardrails.
5. **Grant access.** Access is by Helm-managed roles. Administrator roles are time-limited and privileged; no long-lived keys are issued.
6. **Verify.** An automated compliance scan runs before handover and any failure blocks release.
7. **Hand over.** The requester receives onboarding guidance, the cost view and the contacts for support.
8. **Review.** Accounts are recertified quarterly by the business owner; unused accounts are flagged and closed after notice.

## Controls and records

All steps are recorded on the Deckhand request. Guardrail exceptions need the Head of Cyber Security and are logged. Monthly reports compare the account inventory to the Skyward cost data to detect unregistered accounts.
