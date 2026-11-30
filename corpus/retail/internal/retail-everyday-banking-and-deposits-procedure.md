---
title: "Everyday Banking and Deposits: Dormant Account Review and Unclaimed Balance Preparation Procedure"
id: retail-everyday-banking-and-deposits-procedure
division: retail
classification: internal
doc_type: procedure
owner: "Head of Everyday Banking and Deposits"
version: "1.5"
effective: 2026-03-02
review: 2027-03-02
summary: "How Account Services Operations identifies dormant personal accounts, contacts clients, protects balances and prepares unclaimed balances for transfer."
systems: [tidewater, lighthouse, anchor, notify]
products: [everyday-chequing, everyday-savings, gic]
policies: [records-retention, privacy-policy, kyc-standard]
related: [retail-everyday-banking-and-deposits-overview, tidewater-runbook, records-retention, personal-fee-guide]
---

# Everyday Banking and Deposits: Dormant Account Review and Unclaimed Balance Preparation Procedure

## Purpose and scope

This procedure sets out how Account Services Operations identifies dormant personal deposit accounts, tries to reach the client, protects the balance and prepares unclaimed balances for transfer in line with the Bank Act. It applies to chequing, savings and matured GIC balances held in Tidewater. It does not cover registered plans, which have their own handling, or accounts held by deceased clients.

## Definitions

A **dormant account** is a deposit account with no client-initiated activity for the period set in the unit's service catalogue. Interest postings and fees are not client-initiated activity. An **unclaimed balance** is a balance that remains unclaimed after the notices below have been sent for the period the Bank Act requires.

## Roles

| Role | Responsibility |
|---|---|
| Account Services Analyst | Runs the monthly dormancy report, sends notices, records outcomes |
| Account Services Team Lead | Reviews exceptions, approves holds and closures |
| Head of Account Services Operations | Approves the unclaimed balance transfer file |
| Finance (Financial Reporting) | Confirms the ledger entries in Anchor |
| Compliance (Privacy) | Consulted when a notice returns undeliverable and a trace is proposed |

## Steps

1. **Run the dormancy report.** On the first business day each month the analyst runs the Tidewater dormancy report. Records with an open complaint, a legal hold, an active dispute or a vulnerability flag in Lighthouse are excluded and routed to the team lead.
2. **Check for activity elsewhere.** Confirm the client has no other active relationship (loans, mortgage, cards, other deposit accounts). If so, trigger a service reminder through Lighthouse instead of a dormancy notice.
3. **Send the first notice.** Send a notice by mail and, where consent exists, by email. The notice states the account, balance, the date after which the account will be restricted and how to reactivate it by phone, in branch or in the mobile app.
4. **Apply a restriction.** If there is no response, restrict the account to prevent debits other than client-initiated reactivation. Record the restriction in Tidewater with the notice reference.
5. **Send the second notice.** Send a follow-up notice at the interval in the service catalogue. Record returned mail and do not attempt a trace without Compliance approval.
6. **Waive fees.** Do not charge monthly fees to a restricted dormant account. If fees were charged during dormancy in error, refund them under the remediation procedure.
7. **Prepare the unclaimed balance file.** For balances that meet the statutory requirement, the analyst prepares the transfer file, including client identification data and last contact, and the team lead reviews it.
8. **Approve and transfer.** The Head of Account Services Operations approves the file. Finance books the entry in Anchor and the balance is sent to the required authority. A permanent record is kept.
9. **Handle claims.** If a client later reclaims a balance, follow the claim process of the receiving authority and release the funds once confirmed.

## Controls

- The dormancy report and exclusion logic are reviewed each year by the team lead.
- Four-eyes review on every restriction, fee refund and transfer file.
- A reconciliation of the transfer file to Tidewater and Anchor balances before approval.
- Notice templates are approved by Compliance.

## Records

Notices, outcomes, exclusion reasons, the transfer file and reconciliation are kept under the *Records Management and Retention Policy*. Personal information is handled under the *Enterprise Privacy Policy*.
