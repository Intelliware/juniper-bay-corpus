---
title: "Wealth Operations: Account Transfer-In Processing Procedure"
id: wealth-wealth-operations-procedure
division: wealth
classification: internal
doc_type: procedure
owner: "Head of Wealth Operations"
version: "1.3"
effective: 2026-04-06
review: 2027-04-06
summary: "How Wealth Operations processes an inbound account transfer from another institution."
systems: [ballast, compass, quay, kyc-hub]
policies: [kyc-standard, aml-atf-policy, records-retention]
related: [wealth-wealth-operations-overview, wealth-full-service-brokerage-overview, wealth-direct-investing-overview, kyc-standard]
---

# Wealth Operations: Account Transfer-In Processing Procedure

## Purpose

This procedure sets out how Wealth Operations receives, validates and completes the transfer of a client's investments from another institution into a Juniper Bay Wealth account, whether in cash or in kind, registered or non-registered. A fast and accurate transfer is one of the most visible moments of the client experience.

## Roles

| Role | Responsibility |
|---|---|
| Advisor or Direct Investing client | Initiates the request |
| Transfers Analyst | Validates and submits the transfer |
| Senior Transfers Analyst | Resolves rejects and approves exceptions |
| New Accounts | Confirms the receiving account is open and approved |
| Operations Control | Reconciles received assets to the expected list |

## Steps

1. **Receive the request.** The transfer form is signed by the client and captured in Compass or the Quay online flow, identifying the delivering institution, account type and assets.
2. **Validate the receiving account.** New Accounts confirms the Juniper Bay account is open, the know-your-client record is complete, and the account type matches. A registered plan transfer must be to a matching plan type.
3. **Validate the form.** The Transfers Analyst checks name, account number, signatures, spousal details for registered plans, and whether the form contains assets that cannot be transferred (for example, proprietary products).
4. **Submit.** The Analyst submits the request to the delivering institution through the industry transfer process and records the submission in Ballast.
5. **Track.** The transfer is tracked in the Ballast transfer queue. The Analyst follows up with the delivering institution on any delay and updates the advisor or client.
6. **Handle rejects.** Common reasons are mismatched names, registered status errors and unsupported assets. The Senior Analyst fixes data or works with the advisor to get a corrected form.
7. **Receive the assets.** When assets arrive, Ballast books them at the cost base provided. Operations Control reconciles the received positions against the expected list.
8. **Review cost information.** Missing book values are chased, since they affect tax reporting.
9. **Confirm to the client.** A confirmation is generated, and the advisor is told that assets are available to invest.

## Controls

- Transfers over the daily limit set by Operations Control need a second approval.
- A transfer in is not released for trading until the account has passed know-your-client review.
- An unusual transfer, such as a very large delivery from an unrelated third party, is referred to Anti-Money Laundering under the Enterprise AML/ATF and Sanctions Policy.
- Open transfers are reviewed daily; transfers older than the target are escalated to the Head of Wealth Operations.

## Records

The signed form, the submission and the confirmation are stored with the client's account record and retained under the Records Management and Retention Policy.
