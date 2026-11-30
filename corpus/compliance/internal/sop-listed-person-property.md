---
title: "Terrorist and Listed Person Property Freezing"
id: sop-listed-person-property
division: compliance
classification: internal
doc_type: sop
owner: "Chief Anti-Money Laundering Officer"
version: "2.2"
effective: 2026-02-09
review: 2027-02-09
summary: "How the bank confirms a true match to a listed person, freezes property, reports to FINTRAC, the RCMP and CSIS, and maintains the freeze until it is lawfully released."
systems: [breakwater, undertow]
policies: [aml-atf-policy]
refers_to: [sanctions-name-matching, sanctions-name-matching-parameters]
related: [aml-atf-policy, sema-compliance-mapping, pcmltfa-compliance-mapping, compliance-anti-money-laundering-and-anti-terrorist-financing-procedure, sop-unusual-activity-investigation]
---

# Terrorist and Listed Person Property Freezing

## Purpose

Canadian law prohibits dealing in property owned or controlled by a listed terrorist entity or by a person named in sanctions regulations, and requires immediate reporting. This procedure explains how the bank decides that a screening hit is a true match, how it freezes property, whom it tells, and how it keeps the freeze in place.

## Scope

Clients, beneficial owners, signatories, payment counterparties and any property held, including accounts, safe deposit boxes, securities, loans and insurance policies, for all entities. How hits are generated and scored is in *Sanctions Name Screening Match Scoring* and its parameter schedule.

## Roles

| Role | Responsibility |
|---|---|
| Sanctions screening analyst (Payments) | First review of Breakwater alerts |
| Sanctions investigator | Determines whether the hit is a true match |
| Chief Anti-Money Laundering Officer (CAMLO) | Confirms a true match and authorizes the freeze |
| Legal counsel | Advises on scope, licences and exemptions |
| Regulatory Reporting analyst | Files the reports with FINTRAC and the police and security agencies |
| AML Lead and Operations | Apply the freeze in the product systems |

## Trigger and frequency

The procedure starts when a screening alert in Breakwater, a client report or a law enforcement request suggests a match to a listed person. Payment hits are reviewed on the same business day, and new list publications are loaded and rescreened against the whole client base promptly after publication.

## Procedure

1. The screening analyst reviews the alert in Breakwater by comparing the name, date of birth, country, identification number and address against the list entry.
2. If secondary identifiers clearly differ, the analyst discounts the alert and records the reason. If there is any doubt, or no secondary data is available, the analyst escalates to the sanctions investigator.
3. The investigator gathers further evidence: Mariner KYC records, onboarding documents, account history and, if needed, open-source checks. The client is not contacted about the match.
4. The investigator writes a determination of true match, no match or unresolved. Unresolved cases stay on hold and the related payment or transaction is not released.
5. For a likely true match, the investigator contacts the CAMLO by phone and in writing straight away. The CAMLO confirms the match, with Legal.
6. On confirmation, the CAMLO instructs Operations and the AML Lead to freeze all property of the person. Operations blocks accounts, cards and credit lines in the core systems, and Breakwater places a block on the party record.
7. A freeze does not allow deposits to be refused if law requires otherwise. Legal decides how to treat incoming funds and obligations, and whether a ministerial permit or exemption is relevant.
8. The Regulatory Reporting analyst files the required report to FINTRAC without delay, as a terrorist property report or a listed person property report according to the list.
9. Where the property belongs to a listed terrorist entity, the CAMLO also discloses to the RCMP and CSIS. Disclosures are made by the means those agencies prescribe and are recorded in Undertow.
10. The investigator records everything: the match evidence, the time of confirmation, the freeze actions, the reports made and the people involved.
11. The investigator reviews the freeze at the interval set by the CAMLO, and whenever a new instruction arrives, and updates the inventory of frozen property and its value.
12. A freeze is lifted only on written authority from the CAMLO, after Legal confirms that the person is delisted, a court order or a permit applies, or the match was an error.

## Controls

- Two people review any decision to discount an alert with a strong name match.
- Daily reconciliation of frozen accounts in core systems to the Breakwater block list.
- Quarterly test that list updates were screened across the client base.
- Complete audit trail of who accessed the case.

## Exceptions and escalation

If the investigator cannot reach the CAMLO, the call goes to the named deputy. A transaction in progress when a likely match is found is held and Payments Operations are told at once. Errors in a freeze, such as a missed account, are reported to the CAMLO immediately and corrected the same day.

## Records

Case files, freeze records and reports are retained under the *Records Management and Retention Policy* and for at least the legal minimum.

## Service levels and measures

Payment alerts reviewed in the same business day; time from confirmation to freeze; reports filed without delay; frozen property inventory completeness.

## Related documents

*Enterprise AML/ATF and Sanctions Policy*; *SEMA Compliance Mapping*; *Sanctions Name Screening Match Scoring: Parameter Schedule*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-07-14 | Freeze scope extended to safe deposit boxes | Chief Anti-Money Laundering Officer |
| 2.2 | 2026-02-09 | Release authority clarified | Chief Anti-Money Laundering Officer |
