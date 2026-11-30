---
title: "Information Security Policy"
id: "info-security-policy"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Information Security Officer"
version: "5.0"
effective: 2026-03-01
review: 2027-03-01
summary: "The enterprise policy that sets Juniper Bay's information security objectives, responsibilities and minimum control requirements."
policies: [info-security-policy, access-control-standard, cryptography-standard, vuln-mgmt-standard]
related: [access-control-standard, osfi-b13-compliance-mapping, technology-cyber-security-overview, data-classification]
---

# Information Security Policy

## Purpose

This policy protects the confidentiality, integrity and availability of Juniper Bay's information and the systems that process it. It supports OSFI Guideline B-13 Technology and Cyber Risk Management and is the parent of the technology security standards.

## Scope

It applies to all employees, contractors and third parties who use or manage Juniper Bay information assets, on any entity in the group, in any environment: Bedrock, Drydock, Skyward, vendor-hosted platforms and software-as-a-service.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Chief Information Security Officer | Owns this policy, the security standards and the security architecture; reports to the Technology and Cyber Risk Committee |
| Chief Operating and Technology Officer | Accountable for technology risk; ensures the standards are resourced |
| Heads of Unit and system owners | Apply the controls to systems they own; accept residual risk within delegated authority |
| All employees | Complete annual security awareness training; report suspected incidents promptly |
| Technology Audit (third line) | Independently assures the control framework |

## Policy requirements

1. **Risk-based controls.** Controls are selected by the data classification of the information under the *Data Classification and Handling Standard* and the resilience tier of the system.
2. **Access.** Access follows least privilege and is managed through Helm under the *Access Control Standard*.
3. **Protection of data.** Cryptography and key management follow the *Cryptography and Key Management Standard*.
4. **Secure development and change.** Software follows the *Secure Software Development Standard*; changes follow the *Technology Change Management Standard*.
5. **Vulnerability and threat management.** Vulnerabilities are found, rated and remediated under the *Vulnerability Management Standard*; Lookout provides continuous monitoring.
6. **Third parties.** Suppliers that handle Juniper Bay information are assessed under the Third-Party Risk Management framework before onboarding and periodically after.
7. **Incident response.** Security incidents are handled under the *Technology and Cyber Incident Management Standard*, including regulatory reporting to OSFI where criteria are met.
8. **Awareness.** All staff complete mandatory training; privileged users complete additional role-based training.

## Exceptions

Exceptions are requested through the Bulwark risk register, assessed by Cyber Security, and approved by the system owner and the Chief Information Security Officer. An exception has an expiry date and a compensating control. Exceptions that leave a tier 1 system exposed to a high risk go to the Technology and Cyber Risk Committee.

## Monitoring and reporting

Cyber Security reports control effectiveness, incidents and exceptions monthly to the Technology and Cyber Risk Committee and quarterly to the Risk Committee of the Board.

## Review

The policy is reviewed annually, and after any material incident or regulatory change.
