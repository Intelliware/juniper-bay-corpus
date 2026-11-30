---
title: "Technology and Cyber Risk Committee: Minutes, 2026-01"
id: "tech-risk-committee-minutes-2026-01"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-01-22
summary: "Minutes of the January 2026 Technology and Cyber Risk Committee: mainframe support risk acceptance, certificate expiry and Wave 2 status."
systems: [mainframe, cloud-platform, lookout]
related: [tech-risk-committee-terms-of-reference, technology-quarterly-review-fy2026-q1, mainframe-modernization-status-report]
---

# Technology and Cyber Risk Committee: Minutes, 2026-01

## Attendees

Chair: Chief Operating and Technology Officer. Members present: Chief Information Security Officer; Chief Data and Analytics Officer; Head of Infrastructure and Cloud; Head of Application Engineering; Head of IT Service Management; Head of Technology Resilience. In attendance: Head of Operational Risk (second line); Head of Technology Audit (third line, observer). Secretary: Technology Risk and Governance Office.

## 1. Mainframe operating system support

The Head of Infrastructure and Cloud reported that the current Bedrock operating system release leaves standard vendor support during FY2027. The committee considered extended vendor support against an accelerated upgrade. An upgrade before the batch peak in April was judged to carry more risk to tier 1 systems than the extension.

**Decision:** accept the residual risk and fund extended support for **17 months** at a cost of **CAD 3.9 million**, with a hard stop tied to the Mainframe Modernization offload milestones. The Head of Infrastructure and Cloud will return a revised upgrade plan in September.

## 2. Certificate expiry near miss

A client-facing certificate was renewed with under six hours to expiry after the renewal alert went to a retired distribution list. The Chief Information Security Officer will complete an inventory of certificates on tier 1 systems and move expiry monitoring into Lookout. See the *Cryptography and Key Management Standard*.

**Decision:** certificate inventory completion is added to the committee's tracked actions.

## 3. Cloud Migration Wave 2

The Head of Infrastructure and Cloud reported that twelve services were live on Skyward with no client-visible impact. The committee asked for evidence that exit plans exist for the three workloads with the greatest dependency on the public cloud provider's proprietary services.

## 4. Vulnerability position

Fourteen critical vulnerabilities exceeded their remediation dates at the end of December. The Chief Information Security Officer attributed most to the year-end change freeze. The committee noted the position as Amber.

## Actions

| Action | Owner | Due |
|---|---|---|
| Certificate inventory for tier 1 systems | Chief Information Security Officer | 2026-03-31 |
| Exit plans for three cloud-dependent workloads | Head of Infrastructure and Cloud | 2026-04-30 |
| Revised mainframe upgrade plan | Head of Infrastructure and Cloud | 2026-09-17 |
