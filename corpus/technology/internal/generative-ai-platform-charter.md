---
title: "Generative AI Platform: Programme Charter"
id: "generative-ai-platform-charter"
division: "technology"
classification: "internal"
doc_type: "programme-charter"
owner: "Chief Operating and Technology Officer"
version: "1.1"
effective: 2026-02-23
review: 2027-02-23
summary: "Charter for the Generative AI Platform programme: objectives, scope, milestones, governance and risks."
systems: [estuary, tributary, helm-iam, api-gateway, lookout]
policies: [data-governance-policy, data-classification]
refers_to: [generative-ai-platform-status-report]
related: [data-governance-policy, data-council-terms-of-reference, technology-data-and-analytics-including-ai-overview, generative-ai-platform-status-report]
---

# Generative AI Platform: Programme Charter

## Problem

Business units want to use generative AI for drafting, search over policies, summarisation and code assistance. Without a governed platform, staff would use unapproved external tools, which risks leakage of confidential and client information, and unmanaged model risk. A single controlled platform allows consistent guardrails, logging and cost control.

## Objectives

1. Provide a bank-controlled platform on Estuary for building and running generative AI use cases.
2. Apply guardrails: approved models, retrieval limited to approved content, prompt and output logging, and content filtering.
3. Tier each use case by risk, with approvals matched to the tier by the Data and AI Governance Council.
4. Register models and use cases in the Model Registry (Plumb Line) for OSFI Guideline E-23 model risk expectations.
5. Control cost and avoid dependence on one model provider.

## Scope

**In scope:** platform services, guardrails, prompt registry, evaluation tooling, Helm-integrated access, monitoring through Lookout, a pilot of internal-facing use cases, and a path to production for approved tiers.

**Out of scope:** client-facing generative AI features decided by business divisions (these use the platform but have their own approvals); training foundation models.

## Milestones

| Milestone | Target |
|---|---|
| Guardrails, logging and prompt registry | March 2026 |
| First internal use cases | May 2026 |
| Use-case tiering approved | July 2026 |
| First customer-adjacent use case to council | November 2026 |
| Production service | April 2027 |

Budget, spend and RAG status are in the confidential *Generative AI Platform: Steering Committee Status Report*. Pilot caps and thresholds are held in the confidential minutes of the Data and AI Governance Council.

## Governance

The steering committee is chaired by the Chief Data and Analytics Officer, with the Chief Information Security Officer, the Head of Model Risk Management and the Chief Privacy Officer's delegate. The Architecture Review Board approves the architecture.

## Risks

Inaccurate or ungrounded outputs; leakage of confidential data in prompts; third-party provider concentration; model risk and bias; unauthorised shadow use; usage cost growth. Controls include human review for higher-risk uses, data classification gates and monitoring.
