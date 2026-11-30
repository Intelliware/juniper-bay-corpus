---
title: "Business Continuity and Disaster Recovery Standard"
id: "bcm-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Operating and Technology Officer"
version: "4.3"
effective: 2026-03-20
review: 2027-03-20
summary: "Minimum business continuity and technology disaster recovery requirements, including how recovery objectives are set, documented and tested."
policies: [bcm-standard, operational-resilience-framework]
related: [operational-resilience-framework, technology-technology-resilience-procedure, tidewater-recovery-plan, osfi-e21-compliance-mapping]
---

# Business Continuity and Disaster Recovery Standard

## Purpose and scope

This standard sets the minimum arrangements for business continuity management and technology disaster recovery. It applies to every business unit, every resilience tier 1, 2 and 3 system and the third parties that support them. It supports OSFI Guideline E-21 and Guideline B-13.

## Roles

- **Business owners** define the business impact of an outage and the acceptable recovery for their processes.
- **System owners** (usually Heads in Application Engineering or Infrastructure and Cloud) design and maintain recovery capability.
- **Technology Resilience** maintains the standard, the recovery plan template and the test programme.
- **Operational Risk (second line)** challenges and reviews results.

## Requirements

1. **Business impact analysis.** Each process and system has a business impact analysis, refreshed annually or on material change.
2. **Resilience tiers.** Each system has a tier from 1 (critical) to 4, set from the impact analysis. The tier determines the recovery design and test frequency.
3. **Recovery objectives.** Each tier 1, 2 and 3 system has a recovery time objective and a recovery point objective approved by its business owner. The objectives are documented in the system's confidential recovery plan, not in this standard or in overviews.
4. **Recovery plans.** Every tier 1 and 2 system has a recovery plan covering failover design, dependencies, roles, communications and step-by-step recovery. Plans are reviewed annually and after a material change.
5. **Testing.** Tier 1 systems are tested at least annually by a real recovery; tier 2 systems at least every two years. Results are measured against the objective, and failures raise a remediation action with an owner and a date.
6. **Dependencies.** Dependencies including network, identity (Helm and Mooring), integration (Slipway and Causeway) and third parties are included in plans and tested together.
7. **Third parties.** Critical suppliers provide recovery evidence; plans include a supplier failure scenario.
8. **Business continuity plans.** Business units maintain plans covering loss of premises, people and technology, with manual workarounds where practical.
9. **Crisis management.** A crisis management team with named alternates is available around the clock.

## Exceptions

Exceptions require the approval of the system owner's executive and the Head of Technology Resilience, with an expiry and a compensating measure.

## Monitoring and reporting

Test outcomes and overdue actions are reported quarterly to the Operational Risk Committee and the Technology and Cyber Risk Committee. Reviewed annually.
