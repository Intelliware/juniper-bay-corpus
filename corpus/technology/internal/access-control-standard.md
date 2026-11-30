---
title: "Access Control Standard"
id: "access-control-standard"
division: "technology"
classification: "internal"
doc_type: "policy"
owner: "Chief Information Security Officer"
version: "4.2"
effective: 2026-02-17
review: 2027-02-17
summary: "Requirements for granting, reviewing and removing access to Juniper Bay systems and data."
systems: [helm-iam, mooring-idp]
policies: [access-control-standard, info-security-policy]
related: [info-security-policy, zero-trust-security-charter, technology-cyber-security-procedure, osfi-b13-compliance-mapping]
---

# Access Control Standard

## Purpose and scope

This standard sets how workforce and privileged access is granted, reviewed and removed. It applies to every person and service account that accesses Juniper Bay systems. Client identity and authentication through Mooring is covered in the security architecture documents; workforce access through Helm is covered here.

## Roles

- **Access owners** (managers) request and approve access for their staff.
- **Application owners** define role catalogues and approve access to confidential data.
- **Cyber Security (Identity and Access team)** operates Helm, runs recertifications and monitors privileged use.
- **Technology Audit** tests the controls annually.

## Requirements

1. **Least privilege.** Roles are the unit of access. Direct entitlements outside roles need application-owner approval and expire.
2. **Joiners, movers, leavers.** Access is provisioned from Crewlist events. Leavers lose access on their last day; movers lose prior-role access within five working days.
3. **Authentication.** All workforce access requires multi-factor authentication; phishing-resistant methods are required for privileged roles and for remote access to tier 1 systems. Device posture checks apply through conditional access.
4. **Privileged access.** Administrator rights are granted per session through Helm's privileged access vault, are recorded, and never use shared personal accounts. Break-glass accounts are sealed and their use triggers an alert and a review.
5. **Service accounts.** Every service account has an owner and a purpose, secrets are held in the vault, and credentials rotate on a schedule set in the *Cryptography and Key Management Standard*.
6. **Recertification.** Managers recertify access to confidential data and tier 1 systems quarterly; privileged access is recertified monthly. Unreviewed access is removed.
7. **Segregation of duties.** Conflicting roles, for example payment initiation and approval, are defined by application owners and enforced by Helm rules.
8. **Third-party access.** Contractors and vendors receive time-limited accounts sponsored by an employee, with the same authentication requirements.

## Exceptions

Exceptions follow the process in the *Information Security Policy*. Standing exceptions to multi-factor authentication are not permitted.

## Monitoring

Lookout monitors privileged sessions, dormant accounts and use of break-glass access. Access recertification completion rates are reported to the Technology and Cyber Risk Committee.

## Review

Reviewed annually by the Chief Information Security Officer.
