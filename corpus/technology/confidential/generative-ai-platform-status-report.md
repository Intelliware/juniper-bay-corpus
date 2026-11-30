---
title: "Generative AI Platform: Steering Committee Status Report"
id: "generative-ai-platform-status-report"
division: "technology"
classification: "confidential:technology"
doc_type: "programme-status"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-09-28
summary: "Steering committee status for the Generative AI Platform programme as of September 2026: budget, milestones, risks and decisions."
systems: [estuary, tributary, helm-iam, api-gateway]
refers_to: [generative-ai-platform-charter]
related: [technology-strategy-fy2027, data-council-minutes-2026-05, data-governance-policy]
---

# Generative AI Platform: Steering Committee Status Report

## Overall status

**Amber on scope, green on spend.** The platform is operating as a controlled pilot on Estuary. Production approval is conditional on the Data and AI Governance Council accepting the monitoring evidence for the first customer-adjacent use case.

## Budget

| Item | CAD |
|---|---|
| Approved programme budget | 58.5 million |
| Spend to date | 21.3 million |
| Forecast at completion | 57.9 million |
| Model usage run-rate (monthly) | 0.74 million |

Model usage costs are the main uncertainty. Costs rose in August when two internal tools moved from sampling to full document coverage.

## Milestones

| Milestone | Planned | Status |
|---|---|---|
| Platform guardrails, logging and prompt registry | Mar 2026 | Complete |
| First three internal use cases approved | May 2026 | Complete |
| Use-case risk tiering model approved | Jul 2026 | Complete |
| First customer-adjacent use case to council | Nov 2026 | On track |
| Production service for tier 1 and tier 2 use cases | Apr 2027 | On track |

## Risks and issues

1. Hallucination and grounding quality for policy-question assistants; mitigations include retrieval limited to approved documents and human review.
2. Third-party model provider concentration; the platform abstracts the model so a second provider can be added.
3. Data leakage: prompt and output logging is in place, and the Cyber Security unit monitors for confidential data in prompts through Lookout.
4. Model risk: the Model Risk Committee requires each use case to be registered in the Model Registry (Plumb Line) under OSFI Guideline E-23.

## Decisions needed

- Approve an increase of the pilot user cap and funding for a second evaluation team.
