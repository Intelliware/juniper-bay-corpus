---
title: "Account Transfers In and Out"
id: sop-account-transfers-aton
division: wealth
classification: internal
doc_type: sop
owner: "Head of Wealth Operations"
version: "2.0"
effective: 2026-08-17
review: 2027-08-17
summary: "How Wealth Operations moves client accounts to and from other institutions through the industry transfer system, including timelines, partial and in-kind transfers, rejections and fees."
systems: [ballast, custody-hub]
policies: [kyc-standard, fair-treatment]
refers_to: [wealth-wealth-operations-procedure]
related: [wealth-wealth-operations-procedure, sop-kyc-update-and-suitability, wealth-direct-investing-procedure, kyc-standard]
---

# Account Transfers In and Out

## Purpose

Clients are entitled to move their accounts, and the bank must not delay them. Transfers in and out run through the industry's automated transfer system, with rules on timing and reject reasons. This procedure explains how Wealth Operations handles both directions so that assets move completely, quickly and with the right records.

## Scope

Full, partial, in-cash and in-kind transfers of registered and non-registered accounts between Juniper Bay Wealth and other Canadian dealers and trust companies. Internal transfers between Juniper Bay accounts are processed as journals and are out of scope; the transfer-in procedure in *Wealth Operations: Unit Overview* gives the overview.

## Roles

| Role | Responsibility |
|---|---|
| Transfers Analyst | Validates requests, submits and tracks transfers |
| Senior Transfers Analyst | Resolves rejects, approves exceptions and fee waivers |
| Custody Operations | Moves securities through Custody Hub |
| Advisor | Informs the client of consequences, such as fees and unsupported assets |
| Head of Wealth Operations | Owns the procedure; sees ageing reports |

## Trigger and frequency

A signed transfer authorisation from the client; the tracker is worked every business day.

## Before you start

A signed form, the account numbers on both sides, the asset list, and for registered accounts the plan type and, where applicable, the spouse's consent.

## Procedure

### Transfers in

1. **Validate.** The Transfers Analyst checks that the form matches the Juniper Bay account in Ballast: name, account type and approved know-your-client record.
2. **Submit.** The Analyst submits the request through the transfer system and records the reference and submission time in Ballast.
3. **Track.** The delivering firm must respond within the industry timeline. The Analyst follows up daily on items not responded to, and escalates at the third business day to the delivering firm's contact.
4. **Receive.** On delivery Custody Hub confirms the securities received and Ballast books them at the cost base provided. Operations Control reconciles to the expected list; missing cost information is chased.

### Transfers out

5. **Receive notification.** The receiving firm's request appears in the Ballast queue. The Analyst checks it against the client's record within one business day.
6. **Check the account.** The Analyst identifies restrictions: margin debits, open orders, unsettled trades, a legal hold, loans secured against the account and proprietary products that cannot be moved in kind.
7. **Notify the client.** The Advisor contacts the client about assets that cannot transfer in kind and about transfer fees. Fees are those on the published schedule, and are waived or reimbursed only as approved by the Senior Analyst.
8. **Confirm or reject.** If the data matches and nothing blocks the transfer, the Analyst confirms in the system. A reject is given only for a listed reason, such as mismatched name, wrong account number or missing consent, and the reason is stated so the receiving firm can correct it. A reject never uses a reason the bank cannot document.
9. **Deliver.** Custody Operations delivers the securities and cash by the industry deadline. Cash and securities leave together in the same message where the account is closing.
10. **Partial transfer.** For a partial transfer the Analyst moves only the listed securities or amount, keeping the account's minimum conditions and fee obligations clear with the client.
11. **Close.** After confirmation the Analyst closes the account or marks the transfer complete, issues the final statement and ensures the tax cost information was sent to the receiving firm.

## Controls

- Transfers above a size set by Operations Control require a second approval before release.
- Ballast prevents release from a restricted account.
- The daily ageing report lists transfers older than the target by firm and age; items over the limit are reviewed by the Head of Wealth Operations weekly.
- Transfer out volume and reasons are reported monthly to the Wealth Investment Committee for retention insight.

## Exceptions and escalation

An unusual transfer, such as one to a third party or a very large cash delivery out, is referred to Anti-Money Laundering under the *Enterprise AML/ATF and Sanctions Policy*. A delivering firm repeatedly late is escalated to the Head of Wealth Operations to raise at the industry level.

## Records

Transfer forms, system messages, restrictions and the final statement are retained in Ballast and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Outgoing transfers processed within the industry timeline; percentage of incoming transfers rejected; median days to complete incoming transfers; reject reasons by category.

## Related documents

*Wealth Operations: Unit Overview*; *KYC Update and Suitability Determination*; *Know Your Client Standard*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-08-18 | Added reject reason rule | Head of Wealth Operations |
| 2.0 | 2026-08-17 | Separate in and out sections | Head of Wealth Operations |
