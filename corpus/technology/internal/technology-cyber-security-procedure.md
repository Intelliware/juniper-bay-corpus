---
title: "Phishing Report Triage and Response Procedure"
id: "technology-cyber-security-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Cyber Security"
version: "2.1"
effective: 2026-06-08
review: 2027-06-08
summary: "How the Security Operations Centre triages employee phishing reports and contains campaigns."
systems: [lookout, helm-iam]
policies: [incident-mgmt-standard, info-security-policy]
related: [technology-incident-review-07, incident-mgmt-standard, technology-cyber-security-overview, access-control-standard]
---

# Phishing Report Triage and Response Procedure

## Purpose

To triage reports of suspicious email quickly, contain campaigns that aim to steal credentials or deliver malware, and learn from them. It supports the *Technology and Cyber Incident Management Standard*.

## Scope

Suspicious email, messages and links reported by employees through the report-phishing button, the service desk or the security mailbox, and detections raised by Lookout.

## Roles

- **Triage analyst (Security Operations Centre):** first assessment.
- **Senior analyst:** leads campaign response.
- **Cyber Incident Commander:** takes over where credentials are confirmed stolen or malware executed.
- **Identity and Access team:** disables accounts and revokes sessions.
- **Messaging team:** blocks senders and purges messages.

## Steps

1. **Receive.** A report arrives in the Lookout case queue with the message attached. The analyst acknowledges the reporter.
2. **Assess.** Analyse sender, links and attachments in the sandbox. Classify as spam, phishing or malicious. Check whether other employees received similar messages.
3. **Correlate.** Where several reports or detections match, create a campaign case and assign a senior analyst.
4. **Contain.** Block the sender domain and URLs; purge messages from mailboxes; submit indicators to the web proxy. For malicious attachments, isolate any device that opened them.
5. **Identify exposure.** Search web proxy and sign-in logs for employees who visited the link or entered credentials. Review sign-ins from unfamiliar locations or devices.
6. **Remediate accounts.** For each affected account, disable it, revoke sessions and tokens through Helm and force a password reset and multi-factor re-enrolment. Check for mailbox rules created by the attacker.
7. **Escalate.** Raise a severity 2 incident if credentials were entered and a severity 1 if privileged accounts, client data or payment systems are involved. Notify the Chief Information Security Officer.
8. **Communicate.** Advise affected employees and their managers, and send an alert to the wider workforce when the campaign is broad.
9. **Close and learn.** Record indicators, update detection rules and add the lure to the simulation library. For severity 2 or higher, hold a review under the incident standard.

## Controls and records

All actions are recorded in the Lookout case. A weekly report of phishing volumes, reporting rates and time to contain goes to the Head of Cyber Security. The procedure is exercised twice a year.
