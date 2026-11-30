---
title: "Digital Onboarding Identity Exceptions"
id: sop-digital-onboarding-exceptions
division: digital
classification: internal
doc_type: sop
owner: "Head of Digital Onboarding and Identity"
version: "2.1"
effective: 2026-03-23
review: 2027-03-23
summary: "How the onboarding operations team works applicants whose document or liveness checks fail in Gangway, reviews them manually in Verity, offers a branch fallback and refers suspected fraud."
systems: [onboard, verity, kyc-hub]
products: [digital-onboarding, everyday-chequing, newcomer-package]
policies: [kyc-standard, aml-atf-policy, fraud-mgmt-policy, privacy-policy]
related: [digital-onboarding-operating-guide, onboard-runbook, verity-recovery-plan, sop-newcomer-account-opening, digital-digital-onboarding-and-identity-procedure]
---

# Digital Onboarding Identity Exceptions

## Purpose

When a new client opens an account in the app or online, Gangway asks them to photograph an identity document and take a short liveness video. Verity checks both. This procedure explains what the onboarding operations team does when a check fails or cannot decide, so that genuine applicants are helped quickly and suspicious applications are stopped.

## Scope

Applications from individuals in Gangway for chequing, savings, cards and the newcomer package. Exceptions for existing clients who are re-verifying are included. Business onboarding is out of scope. Identity rules for acceptable documents follow the *Know Your Client Standard*.

## Roles

| Role | Responsibility |
|---|---|
| Onboarding Review Analyst | Works the manual review queue in Verity |
| Onboarding Review Team Lead | Handles complex cases, approves overrides, balances the queue |
| Fraud Analyst, Digital Channels | Investigates referrals and decides on declines |
| Branch Client Service Representative | Completes in-person verification for fallback cases |
| Head of Digital Onboarding and Identity | Owns the procedure and the review capacity |
| Mariner KYC Analyst | Consulted when a match to a watch list or an existing profile appears |

## Trigger and frequency

An application enters the exception queue when Verity returns a refer result: a document cannot be read, the document appears altered, the liveness check fails or is inconclusive, the name or date of birth does not match the credit bureau identity check, or the applicant's age or document type needs a rule check. The queue is monitored continuously from 07:00 to 22:00 ET, every day.

## Before you start

You need the Verity review console, read access to Gangway applications and Mariner KYC, and training in document fraud indicators. You must use the checklist for the applicant's document type.

## Procedure

1. **Pick the next case.** The analyst opens the oldest case in the Verity queue, taking priority cases first, which are those flagged as newcomers with an arrival-date deadline and applicants who have already retried twice.
2. **Read the reason code.** Review the reason: unreadable image, glare, expired document, mismatch of name, failed liveness, or fraud signal.
3. **Review the evidence.** Compare the photo on the document with the liveness frames, check security features and fonts, and compare the data entered by the applicant with the document and the bureau response.
4. **If the cause is quality.** Where the fault is a poor image or a lighting issue and there is no fraud signal, send the applicant a retry message through Signal Flag with specific tips. Allow two retries.
5. **If the identity is confirmed.** Where the analyst is satisfied on the document and the person, record the decision and the evidence in Verity and release the application to Gangway. The profile is created in Mariner KYC.
6. **If the case cannot be resolved.** Offer the fallback: the applicant can complete verification in a branch or through a scheduled video appointment, with an in-person check of original identification under the *Know Your Client Standard*. The case is closed in Verity as Fallback Offered with a reference number the branch can use.
7. **If you suspect fraud.** Do not tell the applicant. Place the application on hold, record the indicators, and refer to the Fraud Analyst, Digital Channels, in the Verity case tool. The Fraud Analyst accepts or returns the referral within two hours.
8. **Decline and report.** If the Fraud Analyst confirms the suspicion, the application is declined with the neutral message. Where the AML/ATF rules apply, the Fraud Analyst consults Financial Crimes about a suspicious transaction report, and the applicant data is flagged in Mariner KYC.
9. **Handle overrides.** Only the Team Lead may approve an override of a failed document check, and only with a second form of documentary identity and a recorded reason. An override of a failed liveness check is not allowed.
10. **Close the case.** Record the outcome and the time. For fallback cases, the branch confirms completion and the Team Lead closes the case when the account is opened or a 30-day period lapses.

## Controls

- Quality sample: the Team Lead re-reviews a sample of approved and declined cases each week.
- Separation of duties: the analyst who approves an exception never approves their own override.
- Reason codes are mandatory and reviewed monthly for patterns.
- Applicant images are available only to staff on the review console and are not downloaded.

## Exceptions and escalation

If the review queue is larger than staff can clear by the end of the day, the Team Lead informs the Head of Digital Onboarding and Identity, who may move staff from other queues. If Verity is down or degraded, follow the manual verification fallback in the *Verity Operations Runbook* and its capacity limits in the *Verity Disaster Recovery and Resilience Plan*, and tell applicants to expect delays. A complaint that an applicant was treated unfairly, for example because of accessibility needs, goes to the *Complaint Handling and Escalation* process, and applicants who cannot use photo capture are offered the branch or an accessible alternative at once.

## Records

Case notes, decisions, reasons and evidence references are kept under the *Records Management and Retention Policy*, and images are retained only for the period set by the *Enterprise Privacy Policy*.

## Service levels and measures

- First review within 30 minutes of entering the queue during staffed hours.
- Cases resolved within four business hours, excluding applicant response time.
- Fraud referrals accepted or returned within two hours.
- Share of cases resolved by retry, by manual approval, by fallback and by decline, reported weekly.

## Related documents

*Know Your Client Standard*; *Verity Operations Runbook*; *Verity Disaster Recovery and Resilience Plan*; *Newcomer Account Opening and Credit Card without History*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | 2025-03-10 | First issue | Head of Digital Onboarding and Identity |
| 2.0 | 2025-12-08 | Branch fallback and appointment option added | Head of Digital Onboarding and Identity |
| 2.1 | 2026-03-23 | Retry limit and override rule clarified | Head of Digital Onboarding and Identity |
