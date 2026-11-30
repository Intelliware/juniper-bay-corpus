---
title: "Retail Credit Decision Strategy Change Review Procedure"
id: risk-retail-credit-risk-procedure
division: risk
classification: internal
doc_type: procedure
owner: "Head of Retail Credit Risk"
version: "1.4"
effective: 2026-04-20
review: 2027-04-20
summary: "How Retail Credit Risk reviews and approves changes to scorecards, cut-offs and decision strategies in the Pilot decision engine."
systems: [pilot, model-inventory, oprisk-grc]
products: [credit-card, personal-loan, personal-loc, overdraft-protection]
policies: [retail-credit-policy, model-risk-policy, fair-treatment]
refers_to: [retail-credit-policy-limits-schedule]
related: [risk-retail-credit-risk-overview, pilot-runbook, retail-credit-policy, model-risk-policy]
---

# Retail Credit Decision Strategy Change Review Procedure

## Purpose and scope

This procedure governs any change to the rules, scorecards, cut-offs, limit assignment or pricing tiers in the Pilot decision engine for cards, personal loans, lines of credit and overdraft. Authority levels and the thresholds that decide who may approve a change are in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Strategy owner, Retail Credit Risk Strategy | Proposes the change and owns the business case |
| Retail Credit Risk analyst | Reviews risk, performs impact analysis |
| Model Validation Lead | Confirms scorecard status and monitoring |
| Compliance reviewer | Checks fair treatment and disclosure |
| Head of Retail Credit Risk | Approves or escalates |
| Pilot release manager | Deploys approved changes through change management |

## Steps

1. **Submit.** The strategy owner submits a change request with the rationale, the segments affected, back-test results and a rollback plan.
2. **Triage.** A Retail Credit Risk analyst classifies the change as minor (parameter within approved ranges), standard (cut-off, limit assignment or rule change) or major (new scorecard or new product).
3. **Impact analysis.** The analyst measures expected approval rate, loss rate and population movement, and checks for adverse impact on protected groups.
4. **Model check.** For scorecard changes, the Model Validation Lead confirms the Model Registry status; a new or materially changed scorecard cannot proceed until the Model Risk Committee has approved it.
5. **Compliance check.** Compliance confirms disclosure and fair treatment.
6. **Decide.** Minor changes are approved by the team lead, standard changes by the Head of Retail Credit Risk, and major changes are referred to the Senior Credit Committee.
7. **Deploy.** The release manager schedules the change through the Technology Change Management Standard, with a pre-release test in the Pilot test environment.
8. **Monitor.** For ninety days after release the analyst compares actual outcomes with forecast and reports variances to the monthly portfolio review.

## Controls

- Four-eyes review of every standard or major change.
- Pilot configuration compared with the approved change before and after release.
- Quarterly sample audit of releases against approvals.
- Emergency changes allowed only for an urgent fraud or defect issue, approved by the Head of Retail Credit Risk and ratified at the next review.

## Records

Requests, analyses, approvals and post-release reports are stored in Bulwark and linked to the Pilot change ticket. Retention follows the Records Management and Retention Policy.
