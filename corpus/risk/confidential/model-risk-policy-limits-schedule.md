---
title: "Model Risk Management Policy: Limits and Delegated Authorities Schedule"
id: model-risk-policy-limits-schedule
division: risk
classification: confidential:risk
doc_type: limits-schedule
owner: "Chief Risk Officer"
version: "3.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Model tiering, validation frequency, performance thresholds, finding remediation timelines and model approval authorities."
systems: [model-inventory, estuary, meridian-risk, ifrs9-engine, riskrate]
policies: [model-risk-policy, ai-use-policy]
related: [model-risk-policy, model-committee-terms-of-reference, risk-model-risk-management-procedure, osfi-e23-compliance-mapping, ai-use-policy]
---

# Model Risk Management Policy: Limits and Delegated Authorities Schedule

## Purpose

This schedule holds the tiering rules, validation cycles, performance thresholds and approval authorities for the *Model Risk Management Policy*. Every model is registered in the Model Registry (Plumb Line) before use. The same tiers apply to AI and machine-learning models, including those in Estuary.

## Model tiers

| Tier | Definition |
|---|---|
| Tier 1 | Model drives capital, provisioning, regulatory reporting or decisions with a financial impact above CAD 90 million a year |
| Tier 2 | Impact between CAD 15 million and CAD 90 million a year, or a client-facing decision model |
| Tier 3 | Impact below CAD 15 million a year and no client-facing decision |

## Validation frequency

| Tier | Full validation | Ongoing monitoring |
|---|---|---|
| Tier 1 | Every 12 months | Monthly |
| Tier 2 | Every 24 months | Quarterly |
| Tier 3 | Every 36 months | Semi-annual |

A model may remain in use for up to 90 days after its validation expires if the Head of Model Risk Management approves; beyond that it must be retired or suspended.

## Performance thresholds

| Measure | Amber | Red |
|---|---|---|
| Population stability index | 0.12 | 0.22 |
| Gini coefficient for a probability of default model | Below 0.62 | Below 0.55 |
| Probability of default back-test, observed to predicted defaults | Outside 0.8 to 1.25 | Outside 0.7 to 1.4 |
| Annual change in a key-driver correlation | 0.15 | 0.30 |

A red measure on a Tier 1 or Tier 2 model is reported to the Model Risk Committee at its next meeting.

## Finding remediation

| Finding severity | Remediation deadline |
|---|---|
| High | 120 days from issue |
| Medium | 240 days |
| Low | 365 days |

An extension is approved by the Model Risk Committee for high findings and by the Head of Model Risk Management otherwise. No more than two extensions are allowed.

## Approval authorities

| Decision | Delegate |
|---|---|
| Approve a Tier 1 model or a material change | Model Risk Committee |
| Approve a Tier 2 model | Head of Model Risk Management |
| Approve a Tier 3 model | Model owner's director, registered with Model Risk Management |
| Model overlay up to 3.5% of modelled expected credit loss | Chief Risk Officer |
| Model overlay above 3.5% | Chief Financial Officer and Risk Committee of the Board |
| Approve a vendor model without source access | Chief Risk Officer |

## Independence

Validators may not have developed or used the model in the last 24 months. Internal Audit reviews validation quality annually.
