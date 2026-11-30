---
title: "Meeting OSFI Guideline E-21 Operational Risk and Resilience: Compliance Mapping"
id: "osfi-e21-compliance-mapping"
division: "technology"
classification: "internal"
doc_type: "regulatory-mapping"
owner: "Chief Operating and Technology Officer"
version: "2.0"
effective: 2026-06-15
review: 2027-06-15
summary: "How Juniper Bay's resilience framework, technology practices and governance address the expectations of OSFI Guideline E-21, with evidence and known gaps."
policies: [operational-resilience-framework, bcm-standard, incident-mgmt-standard]
related: [operational-resilience-framework, bcm-standard, technology-technology-resilience-overview, tech-risk-committee-terms-of-reference]
---

# Meeting OSFI Guideline E-21 Operational Risk and Resilience: Compliance Mapping

## Purpose

This mapping shows how Juniper Bay meets OSFI Guideline E-21 Operational Risk and Resilience. It describes the expectations in plain terms and does not reproduce the guideline. It is regulatory mapping for internal use and is not regulatory guidance.

## Mapping

| Expectation in plain terms | Owner | Where it is addressed | Evidence |
|---|---|---|---|
| Governance: the Board and senior management oversee operational risk and resilience | Chief Operating and Technology Officer; Chief Risk Officer | *Operational Resilience Framework*; Risk Committee of the Board | Committee terms and minutes |
| Identify critical operations and map their dependencies | Head of Technology Resilience with operation owners | Framework component 2; application inventory | Dependency maps by operation |
| Set tolerances for disruption approved by the Board | Risk Committee of the Board | Framework component 3 | Approved tolerance schedule |
| Manage operational risk with an integrated framework (risk and control self-assessment, scenario analysis, loss events) | Chief Risk Officer | Operational risk framework in Bulwark | Risk assessment records |
| Business continuity and disaster recovery plans, tested against severe but plausible scenarios | Head of Technology Resilience | *Business Continuity and Disaster Recovery Standard*; system recovery plans | Annual test results |
| Incident management and communications | Chief Operating and Technology Officer | *Technology and Cyber Incident Management Standard* | Post-incident reviews |
| Third-party risk to critical operations is managed | Head of Third-Party Risk Management | *Cloud Security and Adoption Standard*; Convoy records | Supplier assessments |
| Change is managed for its effect on resilience | Head of IT Service Management | *Technology Change Management Standard* | CAB records |

## Known gaps

| Gap | Remediation | Due |
|---|---|---|
| Dependency maps for six critical operations do not include all fourth-party suppliers | Third-Party Risk Management to extend supplier mapping | 2027-03-31 |
| Testing of combined scenarios (cyber attack plus supplier failure) is limited to tabletop | Technology Resilience to run a live combined exercise | 2027-06-30 |
| Two tier 2 recovery tests overdue | Test dates set in November 2026 | 2026-12-15 |

## Reporting

Status against this mapping is reported to the Operational Risk Committee quarterly and to the Risk Committee of the Board annually.
