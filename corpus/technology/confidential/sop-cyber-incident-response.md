---
title: "Cyber Security Incident Response"
id: sop-cyber-incident-response
division: technology
classification: confidential:technology
doc_type: sop
owner: "Head of Cyber Security"
version: "4.1"
effective: 2026-05-25
review: 2027-05-25
summary: "The security operations playbook for detecting, classifying, containing, eradicating and recovering from cyber incidents, with the bank's response thresholds, notification deadlines and approvals."
systems: [lookout, helm-iam, network]
policies: [incident-mgmt-standard, info-security-policy]
refers_to: [incident-mgmt-standard, sop-major-incident-management]
related: [incident-mgmt-standard, sop-major-incident-management, sop-vulnerability-remediation, sop-privacy-breach-response, lookout-recovery-plan]
---

# Cyber Security Incident Response

## Purpose

This playbook tells the security operations centre, the Chief Information Security Officer's office and their partners exactly how to respond to a cyber incident. It sets the severity thresholds, the response clocks and the approvals the bank applies internally. It supports the *Technology and Cyber Incident Management Standard* and the OSFI Technology and Cyber Security Incident Reporting advisory.

## Scope

Any event that threatens the confidentiality, integrity or availability of bank information or systems through malicious or suspected malicious activity: intrusion, malware, ransomware, account takeover, insider misuse, denial of service and supplier compromise. Operational outages with no security cause use *Major Incident Management*.

## Roles

| Role | Responsibility |
|---|---|
| Security operations analyst (tier 1 and 2) | Triages alerts in Lookout; contains |
| Security operations centre lead | Declares severity; leads the technical response |
| Cyber incident commander | Runs the incident across teams; on call from Cyber Security |
| Chief Information Security Officer | Decides on reporting, escalation and external help |
| Digital forensics lead | Preserves evidence; directs the external forensic firm |
| Identity team | Disables or resets accounts in Helm |
| Network operations | Isolates segments on Tideline Network |
| General Counsel | Privilege, law enforcement and regulatory advice |
| Chief Privacy Officer | Decides on privacy breach notification |
| Head of Corporate Communications and Brand | External and internal statements |
| President and Chief Executive Officer | Approves any ransom payment, with the Board |

## Severity thresholds

| Severity | Criteria |
|---|---|
| 1 | Confirmed compromise of a tier 1 system or a privileged identity, ransomware executing in production, or confirmed exposure of client data of 1,380 or more individuals |
| 2 | Confirmed compromise of 23 or more employee endpoints, a successful intrusion into a tier 2 system, or an exposure of client data under the Severity 1 threshold |
| 3 | Contained malware, blocked intrusion attempts, phishing with no credential entry |

Any suspected incident that cannot be ruled out in the first hour is treated as the higher severity.

## Procedure

1. **Detect.** Lookout raises an alert, a user reports a suspicious message, or a partner notifies us. The analyst opens a security case.
2. **Triage.** A critical alert is picked up and triaged within 4 minutes. The analyst scopes affected hosts and identities and records the first evidence.
3. **Classify.** The SOC lead assigns a severity using the table above and records the reasons.
4. **Declare and page.** For Severity 1 the SOC lead declares and pages the cyber incident commander and the Chief Information Security Officer within 6 minutes. A joint bridge opens with the *Major Incident Management* process, and the incident manager runs service restoration while the commander runs the security response.
5. **Contain.** The commander directs containment. A confirmed compromised privileged credential is disabled in Helm within 42 minutes of confirmation. Network operations isolates affected segments. Containment decisions that stop a tier 1 service need the Chief Operating and Technology Officer's delegate.
6. **Preserve evidence.** The digital forensics lead takes memory and disk images and keeps logs under chain of custody. Evidence and relevant logs are retained for 540 days.
7. **Engage the forensic firm.** For Severity 1, an external forensic firm from the retained panel is engaged through Legal within 3 hours 40 minutes of declaration, to protect privilege.
8. **Brief executives.** The Chief Information Security Officer briefs the Executive Committee within 96 minutes of declaration and then at each decision point.
9. **Decide on reporting.** The Chief Information Security Officer decides with the General Counsel whether the incident is reportable to OSFI. OSFI expects a report within 24 hours of the bank determining the incident is reportable; the bank's internal target is to submit the initial report within 18 hours of that determination. Other regulators and the card networks are notified as the General Counsel directs.
10. **Decide on privacy notification.** Where personal information is involved, the Chief Privacy Officer decides within 31 hours of confirmation whether there is a real risk of significant harm, and starts notification to the Office of the Privacy Commissioner and to individuals as required, following *Privacy Breach Assessment and Reporting*.
11. **Handle extortion.** Any ransom payment requires the approval of the President and Chief Executive Officer and the Chair of the Risk Committee of the Board, after Legal has completed sanctions screening. Negotiation, if any, is conducted only by an external specialist retained through Legal.
12. **Eradicate.** Teams remove malicious access, rotate credentials and secrets, patch the entry point and rebuild affected hosts from known-good images.
13. **Recover.** Services return in the order agreed with the service owners. The commander confirms with enhanced monitoring in Lookout before declaring the incident contained.
14. **Communicate.** Statements to clients, employees and the media are approved by the General Counsel and issued through Corporate Communications and Brand and Signal Flag.
15. **Review.** The commander holds a post-incident review within 13 business days. Actions go to Deckhand with owners and dates and the Technology and Cyber Risk Committee reviews them.

## Controls

- Severity 1 declarations are reviewed by the Head of Cyber Security within two business days.
- Containment actions on privileged accounts are logged in Helm and cross-checked to the case.
- The Chief Information Security Officer's reporting decision is recorded with the reasons, including decisions not to report.
- Two executive tabletop exercises and six technical simulations are run each year; findings are tracked to closure.

## Exceptions and escalation

If the Chief Information Security Officer cannot be reached within the paging window, the deputy takes the role. If the incident involves a person in Cyber Security, the General Counsel appoints an independent lead. Any decision to depart from this playbook is recorded by the commander and approved by the Chief Information Security Officer.

## Records

Case files, evidence logs and decisions are retained under the *Records Management and Retention Policy*, and for evidence the 540 days above or longer if Legal places a hold.

## Service levels and measures

Triage time; time to page; time to contain; notification decisions within their deadlines; reviews completed within 13 business days.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 4.0 | 2025-05-26 | Added severity thresholds | Chief Information Security Officer |
| 4.1 | 2026-05-25 | Added forensic panel and extortion approvals | Chief Operating and Technology Officer |
