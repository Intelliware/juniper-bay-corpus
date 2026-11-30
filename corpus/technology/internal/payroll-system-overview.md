---
title: "Payline System Overview"
id: payroll-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-08-19
review: 2027-08-19
summary: "What Payline does, how it processes payroll for Canadian and US employees and which systems it connects to."
systems: [payroll, crewlist, anchor, current]
policies: [bcm-standard, change-mgmt-standard, data-classification, privacy-policy, third-party-risk-policy, records-retention]
refers_to: [payroll-recovery-plan]
related: [payroll-runbook, payroll-recovery-plan, crewlist-system-overview, anchor-system-overview, current-system-overview]
---

# Payline System Overview

## Purpose

Payline is the payroll processing system for Canadian and US employees. It calculates gross-to-net pay, statutory deductions, benefits deductions and employer contributions, produces pay files and statements and generates year-end tax slips. A missed or incorrect pay run affects every employee, so the system is run to a strict calendar. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Human Resources Officer | Business owner; accepts risk for the platform |
| Head of HR Operations | Pay calendar, payroll rules and employee queries |
| Chief Financial Officer | Owner of the general ledger postings and statutory remittances |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Payroll operations staff** who run and check each pay cycle.
- **HR Operations** who answer employee pay queries.
- **Finance** who review postings and remittances.
- **Employees**, who view pay statements and tax slips.

## Architecture and hosting

Payline is a licensed vendor package, hosted in the vendor's hosting facility under a managed service agreement. Payline is a vendor package hosted by the vendor under a managed service agreement. Employee and compensation data arrives from Crewlist each cycle; the vendor's engine calculates pay and produces direct deposit files; the bank sends deposit files to Current for payment through the EFT service; and a posting file goes to Anchor. Pay statements are published to the employee portal.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crewlist | In | Employee records, compensation, time and absence and banking details |
| Anchor | Out | Payroll journal and remittance postings |
| Current | Out | Direct deposit payment files for employees |

## Data

Payline holds names, addresses, social insurance numbers, bank account details, salary and tax data for employees. This is **Confidential – Internal** sensitive personal information under the *Enterprise Privacy Policy*; access is limited by role and the vendor is bound by the *Third-Party Risk Management Policy* requirements.

## Support and change

Application Engineering is the bank's technical owner. The vendor operates the platform. HR Operations owns the pay calendar and exceptions. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Payline Operations Runbook*.

## Resilience

Pay dates are fixed, so the practical recovery target is to pay employees on time even in a disaster. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Payline Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
