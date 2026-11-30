---
title: "Retail Credit Risk Strategy: Monthly Decision Engine Rule Change and Override Monitoring Procedure"
id: retail-retail-credit-risk-strategy-procedure
division: retail
classification: internal
doc_type: procedure
owner: "Head of Retail Credit Risk Strategy"
version: "2.0"
effective: 2026-06-01
review: 2027-06-01
summary: "How Retail Credit Risk Strategy tests, approves and releases rule changes in Pilot and monitors manual overrides each month."
systems: [pilot, bureau-gateway, riskrate, keelson, cardinal]
products: [personal-loan, personal-loc, credit-card]
policies: [retail-credit-policy, model-risk-policy, change-mgmt-standard]
related: [retail-retail-credit-risk-strategy-overview, pilot-runbook, risk-retail-credit-risk-procedure, model-risk-policy, pilot-system-overview]
---

# Retail Credit Risk Strategy: Monthly Decision Engine Rule Change and Override Monitoring Procedure

## Purpose and scope

This procedure governs how Retail Credit Risk Strategy changes decision rules in Pilot and how it monitors manual overrides of automated decisions. It applies to cards, personal loans, lines of credit and overdraft. The thresholds themselves are set in the *Retail Credit Decisioning Policy* (Confidential) and are not stated here.

## Roles

| Role | Responsibility |
|---|---|
| Credit Strategy Analyst | Prepares the change, runs tests, documents impact |
| Decision Engine Operations Analyst | Builds and deploys the change in Pilot |
| Head of Unsecured or Card Credit Strategy | Approves changes within policy |
| Retail Credit Risk (second line) | Independent review of material changes |
| Model Risk Management | Reviews changes that affect scorecards |

## Rule change steps

1. **Raise a change request.** A change request records the rationale, the expected effect on approval and loss, the product, and the policy clause relied on. If the change would move a limit or cut-off beyond what the policy allows, stop and take it to the policy owner in Risk.
2. **Run impact analysis.** The analyst simulates the change on a recent application sample and calculates approvals, referrals and expected losses, including differences across client groups for fair treatment.
3. **Peer and second-line review.** A second analyst reviews the logic. Material changes, and any change touching a scorecard, are sent to Retail Credit Risk and Model Risk Management.
4. **Approve.** The relevant Head of Credit Strategy approves. Changes above the delegated level go to the Senior Credit Committee.
5. **Test in non-production.** Decision Engine Operations builds the change in the test environment and runs a regression pack.
6. **Release.** Release follows the *Technology Change Management Standard*, with a Change Advisory Board slot where required. A rollback plan is recorded.
7. **Post-release monitoring.** Approval, referral and decline rates are checked daily for the first week and compared to the simulation.

## Monthly override monitoring

1. Decision Engine Operations extracts all manual overrides of automated outcomes by underwriters and branch managers.
2. Portfolio Analytics calculates override rates by team, reason and outcome, and the performance of overridden accounts against comparable accounts.
3. Anything outside the tolerance in the policy is investigated by the Head of Unsecured Credit Strategy, with a written response to the Senior Credit Committee.
4. Patterns of overrides that look inconsistent across clients are referred to Compliance for fair treatment review.
5. The monthly pack is signed by the Head of Retail Credit Risk Strategy.

## Controls

- Segregation: the person who builds a change does not approve it.
- Version history for every rule set in Pilot.
- Quarterly reconciliation between the rule set in production and the approved documentation.
- Override reasons are mandatory fields in Pilot.

## Records

Change requests, test results, approvals and monitoring packs are retained under the *Records Management and Retention Policy* and are available to Internal Audit and Risk.
