---
title: "Payments Risk Policy"
id: payments-risk-policy
division: payments
classification: internal
doc_type: policy
owner: "Chief Risk Officer"
version: "4.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Policy for identifying, measuring, limiting and reporting payments risk at Juniper Bay Payments, with numeric limits held in a confidential schedule."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, treasury-ops]
policies: [payments-risk-policy, operational-risk-framework]
refers_to: [payments-risk-policy-limits-schedule]
related: [payments-risk-policy-limits-schedule, payments-risk-committee-terms-of-reference, payments-canada-rules-compliance-mapping, rpaa-compliance-mapping]
---

# Payments Risk Policy

## Purpose

This policy sets how Juniper Bay Payments identifies, measures, limits and reports the risks that arise from moving money for clients: operational, settlement, counterparty, fraud, sanctions and technology risk. It supports the group's compliance with the Retail Payment Activities Act and the Payments Canada by-laws and rules for Lynx, ACSS and the Real-Time Rail. It follows the *Operational Risk Management Framework*.

## Scope

The policy applies to every payment service run by Juniper Bay Payments: wires, Lynx, EFT, Real-Time Rail, card processing and merchant acquiring, and to the people, processes and systems that support them.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Approves the policy and the limits schedule; reviews limits yearly |
| President, Juniper Bay Payments | Accountable for payments risk and for the risk appetite in the division |
| Payments Risk Committee | Monitors risk, approves exceptions and receives incident reports |
| Head of Payments Operations | Operates controls, monitors exposure and manages incidents |
| Head of Payments Technology | Maintains resilience, security and technical controls |
| Heads of units | Own risks and controls in their units |
| Compliance | Second-line oversight of regulatory obligations |

## Requirements

1. **Limits.** Client exposure, counterparty settlement exposure, loss events and service objectives are limited as set out in the confidential *Payments Risk Policy: Limits and Delegated Authorities Schedule*. Limits are monitored intraday where practicable.
2. **Release controls.** Payments are released under four-eyes control and a documented approval ladder by value. The creator of a payment never approves it.
3. **Resilience.** Critical payment services have continuity and recovery plans tested at least yearly, consistent with the *Business Continuity and Disaster Recovery Standard*.
4. **Incidents.** Incidents are declared, communicated and reviewed under the *Payment Incident Runbook*, with a review within five business days of a severe incident and tracking of actions to closure.
5. **Change.** Changes to payments systems follow the *Technology Change Management Standard* and consider the dependencies on the rails.
6. **Third parties.** Providers that support payments are managed under the *Third-Party Risk Management Policy*.
7. **Regulatory.** The policy is mapped to the Retail Payment Activities Act and Payments Canada rules; see the compliance mappings.

## Exceptions

An exception to a limit or requirement needs written approval from the Payments Risk Committee, or from the Chief Risk Officer where the schedule says so, and an expiry date. Temporary increases of client limits follow the delegations in the schedule.

## Monitoring and reporting

Payments Operations reports exposure, incidents, losses and service levels monthly to the Payments Risk Committee. Material breaches are reported to the Chief Risk Officer as soon as they are known.

## Review

The policy and schedule are reviewed every year by the Chief Risk Officer.
