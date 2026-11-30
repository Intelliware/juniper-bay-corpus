---
title: "Vulnerability Management Standard"
id: "vuln-mgmt-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Information Security Officer"
version: "3.4"
effective: 2026-07-01
review: 2027-07-01
summary: "How vulnerabilities in Juniper Bay systems are discovered, rated, remediated and reported."
systems: [lookout, devops]
policies: [vuln-mgmt-standard, info-security-policy, change-mgmt-standard]
related: [info-security-policy, technology-cyber-security-procedure, sdlc-standard, osfi-b13-compliance-mapping]
---

# Vulnerability Management Standard

## Purpose and scope

This standard defines how Juniper Bay finds and fixes vulnerabilities in infrastructure, applications, endpoints and cloud services. It applies to all systems, including vendor-hosted ones where the contract allows testing or requires attestation.

## Roles

- **Cyber Security (Vulnerability Management team):** runs scanners, rates findings and tracks remediation.
- **System owners:** remediate findings on their systems within the required timeframes.
- **Infrastructure and Cloud and Application Engineering:** deploy patches through the change process.
- **Technology and Cyber Risk Committee:** sets the risk-appetite tolerance for overdue critical vulnerabilities; the tolerance is in the committee's confidential minutes.

## Requirements

1. **Discovery.** Authenticated scans run at least weekly on infrastructure, on every build in Shipwright for application dependencies, and continuously for cloud configuration. Internet-facing systems also receive an annual independent penetration test and a quarterly external scan.
2. **Rating.** Findings are rated critical, high, medium or low using the vendor score adjusted for exploitability, exposure and the resilience tier of the system. A vulnerability exploited in the wild is rated critical.
3. **Remediation timeframes.** Critical findings are fixed within 15 days, high within 30 days, medium within three months and low within six months. Internet-facing critical findings on tier 1 systems are fixed within 72 hours or mitigated.
4. **Emergency patching.** Zero-day exploits follow the emergency change path in the *Technology Change Management Standard* with Cyber Security approval.
5. **Exceptions.** If a fix cannot be applied in time, the system owner raises a risk acceptance with a compensating control and expiry. Acceptance of a critical finding beyond 60 days needs the Chief Information Security Officer.
6. **End-of-support software.** Components within twelve months of end of support are flagged and tracked to retirement; extended-support decisions go to the Technology and Cyber Risk Committee.
7. **Reporting.** Overdue findings are reported monthly by unit; the number overdue against tolerance appears in the committee pack.

## Monitoring and review

Lookout correlates scan data with threat intelligence. This standard is reviewed annually.
