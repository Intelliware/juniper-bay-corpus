---
title: "Secure Software Development Standard"
id: "sdlc-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Information Security Officer"
version: "3.3"
effective: 2026-05-15
review: 2027-05-15
summary: "Security requirements for designing, building, testing and releasing software at Juniper Bay."
systems: [devops]
policies: [sdlc-standard, vuln-mgmt-standard, change-mgmt-standard]
related: [technology-application-engineering-procedure, technology-application-engineering-overview, vuln-mgmt-standard, info-security-policy]
---

# Secure Software Development Standard

## Purpose and scope

This standard builds security into the way software is designed, built and released. It applies to software developed by Juniper Bay staff or contractors, including configuration-as-code, and to vendor customizations where the bank controls the code.

## Roles

- **Application owners and engineering leads:** accountable for applying the standard to their systems.
- **Security champions:** engineers in each team who coordinate security activities.
- **Cyber Security (Application Security team):** provides tools, reviews and testing.
- **Enterprise Architecture:** provides reference architectures and approves tier 1 designs.

## Requirements

1. **Design.** Systems of resilience tier 1 and 2 have a threat model before build, reviewed by Application Security, and a design approved by the Architecture Review Board.
2. **Secure coding.** Teams follow the secure coding guidelines; code is peer reviewed before merge, with a second reviewer for security-sensitive changes.
3. **Pipeline controls.** All builds run in Shipwright, which performs static analysis, dependency checks, secret scanning and container image scanning. Critical findings block a release.
4. **Dependencies.** Third-party and open-source components come from approved registries, with a software bill of materials retained per release.
5. **Testing.** Security testing includes dynamic testing for internet-facing apps and an independent penetration test before first production release and after major changes.
6. **Secrets.** No secrets in source; secrets are injected at deploy time from the vault.
7. **Environments.** Production data is not used in lower environments without masking; developers have no standing production access.
8. **Release.** Releases are tied to approved change records under the *Technology Change Management Standard* and signed artifacts are promoted, never rebuilt.
9. **Generative AI assistance.** Use of code assistants follows the Data and AI Governance Council's approved list and must not send confidential code or data to unapproved services.
10. **Decommissioning.** Retired systems have their data archived and credentials revoked.

## Exceptions, monitoring and review

Exceptions follow the *Information Security Policy* process. Application Security reports pipeline coverage and unresolved findings monthly. Reviewed annually.
