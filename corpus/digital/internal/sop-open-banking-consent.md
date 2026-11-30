---
title: "Open Banking Consent and Data-Sharing Disputes"
id: sop-open-banking-consent
division: digital
classification: internal
doc_type: sop
owner: "Head of Open Banking (consumer-driven banking)"
version: "1.4"
effective: 2026-08-17
review: 2027-08-17
summary: "How Openwater manages the consent lifecycle for third-party data sharing, checks accreditation, processes revocation, and handles disputes and liability."
systems: [open-banking, api-gateway]
products: [open-banking-connect]
policies: [privacy-policy, third-party-risk-policy, info-security-policy, complaint-handling-policy]
related: [open-banking-connect-operating-guide, open-banking-runbook, open-banking-recovery-plan, digital-open-banking-consumer-driven-banking-procedure, sop-complaint-handling]
---

# Open Banking Consent and Data-Sharing Disputes

## Purpose

Under consumer-driven banking, clients can ask the Bank to share their account data with an accredited third party. This procedure explains how Juniper Bay captures and keeps track of the client's consent, checks that the third party is allowed to receive data, stops sharing when a client revokes consent, and resolves disputes about who is responsible.

## Scope

Data-sharing requests for personal deposit and credit card accounts received through Causeway and managed in Openwater. It covers the consent lifecycle, accreditation checks, revocation, and disputes raised by clients or by third parties. Complaints about unrelated matters follow *Complaint Handling and Escalation*.

## Roles

| Role | Responsibility |
|---|---|
| Open Banking Operations Analyst | Monitors consents, processes revocation exceptions, works disputes |
| Open Banking Operations Lead | Approves suspensions of a third party and dispute outcomes |
| Third-Party Risk Analyst | Confirms accreditation status and ongoing standing |
| Privacy Office | Consulted on consent wording and on any suspected misuse of data |
| Compliance (Consumer Protection) | Consulted on liability and fair-treatment questions |
| Head of Open Banking | Owns the procedure, approves onboarding or removal of third parties |
| Contact Centre Open Banking Specialist | Handles client enquiries and revocation requests by phone |

## Trigger and frequency

Each consent request, revocation, accreditation change or dispute starts a case. Accreditation checks run on onboarding of a third party and daily thereafter against the register. A weekly review is held for consents nearing expiry.

## Before you start

You need the Openwater operations console, access to the accreditation register feed, and read access to the Causeway request logs. Disputes need the consent record identifier from the client or the third party.

## Procedure: consent lifecycle

1. **Confirm accreditation at request.** When a third party sends a consent request, Openwater checks that the third party is on the accredited list and that the data it asks for matches the scope it is accredited for. A request that fails the check is rejected automatically.
2. **Authenticate the client.** Openwater redirects the client to the Bank's own sign-in in Gull or Shorefront. The third party never sees credentials.
3. **Present the consent.** The client sees what data will be shared, why, for how long and how to withdraw. The client selects the accounts and confirms. The consent is stored with a version of the wording.
4. **Issue the access token.** Openwater issues a limited token to the third party through Causeway, valid for the consent period.
5. **Remind the client.** The client dashboard lists active consents. Signal Flag sends a reminder before a consent expires, and a notice when data has been shared for a first time.
6. **Renew or expire.** The client must actively re-confirm. If not renewed, access stops at expiry and the record is closed.

## Procedure: revocation

1. **Receive the request.** A client may revoke in the dashboard at any time. If the client calls or visits a branch, the specialist revokes on the client's behalf in Openwater while the client is present.
2. **Stop sharing.** Openwater revokes the token immediately and Causeway refuses further calls. The Operations Analyst confirms in the console that no calls succeed afterwards.
3. **Notify.** Openwater tells the third party that the consent has ended, and the client receives confirmation.

## Procedure: accreditation and suspension

1. The Third-Party Risk Analyst reviews the register change feed each business morning.
2. If a third party loses or has its accreditation suspended, the analyst notifies the Operations Lead, who suspends the third party in Openwater within two hours and revokes active consents.
3. If the Bank sees misuse, such as calls outside the consented scope or abnormal volume, the Operations Lead may suspend immediately, and the Privacy Office is told on the same day.

## Procedure: disputes

1. **Open a case.** The Operations Analyst records the client, consent identifier, the third party, and what is disputed (unrecognized consent, data shared after revocation, wrong scope).
2. **Collect evidence.** Pull the consent record, wording version, Causeway logs and the revocation timeline. Request the third party's records within five business days.
3. **Decide.** The Operations Lead decides whether the Bank or the third party is responsible. The Bank is responsible for errors in its own consent capture, authentication or revocation. The third party is responsible for what it does with data after it has been lawfully shared.
4. **Remediate.** Where the Bank is at fault, correct the record, tell the client, and refer for compensation in line with the *Fair Treatment of Customers and Vulnerable Clients Policy*. Where the third party is at fault, notify the third party, ask for deletion and report to the regulator as required.
5. **Close.** Tell the client the outcome in writing. If unhappy, the client can use the complaint process.

## Controls

- Consent wording is versioned and approved by the Privacy Office.
- Daily reconciliation of active tokens in Openwater against consent records.
- Weekly sample test that revoked consents no longer return data.
- Quarterly review of dispute outcomes by Compliance.

## Exceptions and escalation

If revocation fails technically, the analyst blocks the token at Causeway and raises an incident under *Major Incident Management* when more than one client is affected. A suspected data breach goes to the *Privacy Breach Assessment and Reporting* procedure at once. A dispute that cannot be resolved within 30 days is escalated to the Head of Open Banking and Compliance.

## Records

Consent records, versions, logs and dispute files are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Revocation takes effect immediately; failure is treated as an incident.
- Third-party suspension within two hours of a loss of accreditation.
- Disputes answered within 30 days, with an acknowledgement in two business days.
- Share of consents renewed before expiry.

## Related documents

*Openwater Operations Runbook*; *Connected Apps: Staff Operating Guide*; *Complaint Handling and Escalation*; *Privacy Breach Assessment and Reporting*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-09-01 | First issue | Head of Open Banking |
| 1.2 | 2026-02-09 | Added dispute liability rules | Head of Open Banking |
| 1.4 | 2026-08-17 | Daily accreditation feed check | Head of Open Banking |
