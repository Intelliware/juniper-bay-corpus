---
title: "Cloud Security and Adoption Standard"
id: "cloud-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Operating and Technology Officer"
version: "3.0"
effective: 2026-04-15
review: 2027-04-15
summary: "Security and adoption requirements for using public cloud and software-as-a-service at Juniper Bay."
systems: [cloud-platform, private-cloud]
policies: [cloud-standard, procurement-policy]
related: [cloud-migration-wave-3-charter, technology-infrastructure-and-cloud-overview, technology-infrastructure-and-cloud-procedure, osfi-b13-compliance-mapping]
---

# Cloud Security and Adoption Standard

## Purpose and scope

This standard governs how Juniper Bay adopts public cloud, private cloud and software-as-a-service. It implements OSFI Guideline B-10 Third-Party Risk Management and Guideline B-13 Technology and Cyber Risk Management for cloud workloads. It applies to every workload hosted on Skyward and every software-as-a-service product that holds Juniper Bay data.

## Roles

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Approves this standard and accepts residual cloud risk |
| Head of Infrastructure and Cloud | Owns Skyward and the landing zone controls |
| Head of Cyber Security | Owns cloud security guardrails and monitoring |
| Head of Enterprise Architecture | Approves cloud designs through the Architecture Review Board |
| Third-Party Risk Management | Assesses providers and monitors concentration |
| System owners | Operate workloads within the guardrails |

## Requirements

1. **Approved landing zone only.** Production workloads run in accounts vended through the Skyward landing zone, which enforces network segmentation, logging, encryption and tagging by default.
2. **Data residency.** Client personal information is stored and processed in Canada unless the Chief Privacy Officer and Chief Information Security Officer approve an exception.
3. **Data classification gate.** Restricted data may not be placed in a software-as-a-service product without security and privacy assessment. See the *Data Classification and Handling Standard*.
4. **Identity.** Cloud administrators use Helm-managed, time-limited privileged roles; no long-lived keys.
5. **Resilience.** Tier 1 and tier 2 workloads need a documented recovery design, tested under the *Business Continuity and Disaster Recovery Standard*. Concentration limits set by the Technology and Cyber Risk Committee apply to regions; limits are held in the committee's confidential minutes.
6. **Exit.** Each material cloud arrangement has an exit plan covering data return, portability and a stressed exit.
7. **Cost and tagging.** Every resource carries an owner and cost-centre tag.
8. **Third-party assessment.** Providers are assessed before use and reviewed at least annually, with notification obligations written into contracts.

## Exceptions

Exceptions need Architecture Review Board approval and the Head of Cyber Security's agreement, with a defined expiry.

## Monitoring and review

Cloud security posture is monitored continuously and reported monthly. The standard is reviewed annually.
