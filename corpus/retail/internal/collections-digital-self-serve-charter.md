---
title: "Collections Digital Self-Serve: Programme Charter"
id: collections-digital-self-serve-charter
division: retail
classification: internal
doc_type: programme-charter
owner: "Group Head, Personal Banking"
version: "1.0"
effective: 2026-02-02
review: 2027-02-02
summary: "Charter for Collections Digital Self-Serve: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [salvage, gull, lighthouse, keelson, cardinal, notify]
products: [hardship-programme, personal-loan, credit-card]
policies: [fair-treatment, privacy-policy, change-mgmt-standard]
refers_to: [collections-digital-self-serve-status-report]
related: [retail-collections-and-recoveries-overview, retail-collections-and-recoveries-procedure, salvage-system-overview, gull-system-overview, retail-operating-model]
---

# Collections Digital Self-Serve: Programme Charter

## Problem statement

Today most clients who miss a payment are reached by phone or letter and arrange a solution with an agent. Many would prefer to resolve a missed payment themselves in the mobile app, and many do not answer unknown calls. Agent-led contact is expensive and, for clients in short-term difficulty, can feel intrusive. The programme gives clients a way to act at the first sign of difficulty and frees agents for complex cases and vulnerable clients.

## Objectives

1. Let clients with an early-stage delinquency pay, set up a short payment arrangement, or ask about the Financial Hardship Programme in the mobile app.
2. Keep arrangements made digitally as durable as agent-set arrangements.
3. Detect and respect client vulnerability and offer a live agent hand-off at any point.
4. Reduce outbound call volumes without breaching contact rules in the *Retail Collections Strategy* (Confidential).
5. Record every digital action in Salvage as the system of record.

## Scope

**In scope:** a self-serve journey in the Juniper Bay mobile app (Gull) for personal loans, lines of credit and overdrafts serviced in Keelson, then credit cards in Cardinal; affordability questions; payment arrangement set-up; hardship application intake; reminders through Notify; reporting.

**Out of scope:** mortgage delinquency (handled in Mooring Servicing), external agency placement changes, and legal action workflows.

## Milestones

| Phase | Milestone |
|---|---|
| 1 | Design and conduct review (early 2026) |
| 2 | Pilot with a limited group of clients (summer 2026) |
| 3 | Pilot gate review (autumn 2026) |
| 4 | Rollout to Keelson products, then to cards (FY2027) |

Budget, pilot results and RAG status are in the *Collections Digital Self-Serve: Steering Committee Status Report*, which is confidential to Personal Banking.

## Governance

- **Sponsor:** Group Head, Personal Banking.
- **Programme lead:** Head of Collections and Recoveries.
- **Steering committee:** meets monthly with the Head of Card Services, the Head of Personal Lending, the Chief Digital Officer's delegate, a Compliance representative and a Finance business partner.
- Conduct reviews are mandatory before each release that changes a journey or a contact rule.

## Dependencies

- **Salvage** APIs for arrangements and the account state; **Keelson** and **Cardinal** for balances; **Lighthouse** for the vulnerability flag and the client view; **Gull** for the in-app journey; **Notify** for reminder messages.
- The Digital Product Council for journey design and the design system.
- Compliance approval for client messages.
- The *Privacy Notice* and *Enterprise Privacy Policy* for data use.

## Risks

| Risk | Mitigation |
|---|---|
| Digital journey misses a client in distress | Affordability prompts and a visible agent option, reviewed under the *Fair Treatment of Customers and Vulnerable Clients Policy* |
| Salvage releases breach contact rules | Automated call-window and contact-rule tests in the release pipeline |
| Low digital adoption | Targeted nudges and clear messaging |
| Arrangement quality falls | Compare durability against agent arrangements |

## Success measures

Share of early-stage contacts resolved digitally, durability of arrangements, hardship intake quality, complaint rates and call volumes. Targets are in the confidential *Personal Banking Strategy FY2027*.
