---
title: "Personal Account Opening in Branch"
id: sop-account-opening-branch
division: retail
classification: internal
doc_type: sop
owner: "Head of Branch Network"
version: "2.3"
effective: 2026-02-02
review: 2027-02-02
summary: "How a branch employee identifies a new client, completes the regulatory questions, opens a personal deposit account and hands over the product and its disclosures."
systems: [teller-one, kyc-hub, tidewater, lighthouse]
products: [everyday-chequing, everyday-savings, premium-chequing]
policies: [kyc-standard, aml-atf-policy, privacy-policy]
related: [sop-pep-determination, kyc-standard, personal-fee-guide, everyday-chequing-operating-guide, sop-vulnerable-client-and-financial-abuse]
---

# Personal Account Opening in Branch

## Purpose

This procedure tells branch employees how to open a personal chequing or savings account for an individual who is present in the branch. It makes sure the client is identified under the *Know Your Client Standard*, that the required regulatory questions are asked and recorded, and that the client leaves with the disclosures the Bank Act requires.

## Scope

In scope: individual personal accounts opened face to face in a Juniper Bay branch, including joint accounts where every holder attends. Out of scope: accounts opened in Gangway (see *Digital Onboarding Identity Exceptions*), newcomer packages (see *Newcomer Account Opening and Credit Card without History*), business accounts, minors' accounts and accounts for clients lacking capacity.

## Roles

| Role | Responsibility |
|---|---|
| Personal Banking Advisor | Responsible. Identifies the client, completes the application, opens the account |
| Branch Manager | Approves any exception to identification and any account for a client with a positive PEP or sanctions indicator |
| Compliance (AML Operations) | Consulted on politically exposed person and heads-of-international-organization determinations |
| Branch Operations Clerk | Performs next-day file review |

## Trigger and frequency

A client asks to open an account, or accepts a referral in Lighthouse. Opening is done at the time of the visit; it is not left half-finished across days.

## Before you start

- Teller One profile with the account opening entitlement, and read access to Mariner KYC and Lighthouse.
- Two pieces of original, valid, unexpired identification, or one government-issued photo document verified through the authentication-in-person method set out in the *Know Your Client Standard*.
- The current product sheet and *Personal Banking Fee Guide* for the chosen product.

## Procedure

1. **Search first.** The advisor searches Lighthouse and Mariner KYC for an existing client record. If one exists, update it; never create a second customer number.
2. **Verify identification.** The advisor inspects the original document in the presence of the client, compares the photo and enters the document type, number, issuer, country and expiry in Teller One. A photocopy or an expired document is not accepted.
3. **Record the method.** Choose one of the permitted methods (government photo identification, credit file match through Bureau Gateway, or dual-process). Teller One will not advance without a method.
4. **Ask the third-party question.** Ask whether anyone else will give instructions on the account or provide funds for it. Record the answer and, if yes, the name, relationship and reason.
5. **Ask the PEP and head-of-organization questions.** Read the questions as written. A "yes", or any hesitation, stops the opening; follow *Politically Exposed Person and Head of International Organization Determination* and call AML Operations before continuing.
6. **Capture occupation and expected activity.** Record occupation in the client's words and the expected deposit and withdrawal pattern. Do not use "self-employed" or "retired" alone.
7. **Select the product.** Confirm what the client needs, explain the monthly fee and the ways it can be reduced, and record that the fee was explained.
8. **Collect consents.** Capture privacy consent, marketing consent (separate, optional) and the electronic-delivery choice.
9. **Submit.** Teller One sends the application to Mariner KYC, which returns a risk rating. A high rating routes to the Branch Manager under step 12.
10. **Open the account.** On a pass, Tidewater creates the account number. Print or send electronically the account agreement, the information box and the *Personal Banking Fee Guide*.
11. **Fulfil.** Order the debit card, enrol the client in online banking and the mobile app, and set up alert preferences with Signal Flag.
12. **Handle holds and exceptions.** If a Mariner KYC result is "refer", the Branch Manager reviews the file the same day; funds may not be deposited until the referral is cleared.
13. **Complete the file.** Scan the signed documents to the client record in Lighthouse before the client leaves.

## Controls

- Identification fields are mandatory in Teller One and cannot be saved blank.
- The Branch Operations Clerk reviews every account opened the previous business day against the checklist, by 12:00 the next business day.
- Compliance samples a set of openings each quarter for method and PEP question quality.
- An advisor cannot approve their own exception.

## Exceptions and escalation

If the client cannot produce acceptable identification, the advisor does not open the account and explains what is accepted. A suspicion of fraud or false identification goes to the Branch Manager immediately and is reported through the fraud referral process; do not tip off the client. Unresolved Mariner KYC referrals older than two business days go to the Head of Branch Network.

## Records

Identification details, questionnaires, consents and the signed agreement are kept under the *Records Management and Retention Policy*, at least five years after the account is closed.

## Service levels and measures

- Standard opening completed in one visit, with a target of 30 minutes.
- 100 percent of openings carrying a completed next-day review.
- Quarterly rate of files with identification or PEP defects reported to the Branch Network leadership team.

## Related documents

*Know Your Client Standard*, *Personal Banking Fee Guide*, *Everyday Chequing: Staff Operating Guide*, *Vulnerable Clients and Suspected Financial Abuse*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.2 | 2025-08-11 | Added Bureau Gateway credit file method | Head of Branch Network |
| 2.3 | 2026-02-02 | Added next-day review time and PEP stop rule | Head of Branch Network |
