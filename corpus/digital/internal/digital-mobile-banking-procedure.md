---
title: "Staged App Release and Rollback Procedure"
id: digital-mobile-banking-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Mobile Banking"
version: "2.1"
effective: 2026-07-06
review: 2027-07-06
summary: "How the Mobile Banking unit releases a new version of the Juniper Bay mobile app in stages, monitors it and rolls back."
systems: [gull, notify]
related: [gull-runbook, digital-mobile-banking-overview, gull-system-overview, digital-channel-standard]
---

# Staged App Release and Rollback Procedure

## Purpose

This procedure describes how a new version of the Gull app is released to clients in stages, how it is monitored and how it is rolled back. It applies to every release on the two-week train. It supports the *Technology Change Management Standard* and the *Secure Software Development Standard*.

## Roles

| Role | Responsibility |
|---|---|
| Release manager | Runs the release; owns the go and no-go decision to expand |
| Head of Mobile Banking | Approves releases that change money movement or authentication |
| Quality lead | Confirms test evidence and device coverage |
| Design System and Accessibility representative | Confirms accessibility checks |
| Site reliability on-call | Monitors the rollout |
| Cyber Security representative | Confirms scans and signing |

## Steps

1. **Cut the release branch** on the Tuesday of week one. Only fixes enter after the cut.
2. **Run the pipeline in Shipwright:** unit, integration and end-to-end tests, static analysis, dependency and secret scanning, and accessibility tests.
3. **Complete device lab testing** on the supported device matrix, including the oldest supported operating system versions.
4. **Hold the readiness review** on the Monday of week two. The release manager presents test results, open defects with severity, accessibility findings and the feature flags that gate new functionality. The Head of Mobile Banking approves.
5. **Submit to the app stores** and wait for review; the submission is signed with keys held under the *Cryptography and Key Management Standard*.
6. **Stage the rollout.** Release to a small share of devices on the first day, expand daily if the gates are met, and finish by day five.
7. **Watch the gates.** Crash-free sessions, login success, error rates and store review ratings are compared with the previous release at each expansion point.
8. **Expand or hold.** The release manager decides each day; any gate failure holds the rollout.
9. **Roll back if needed.** Stop the rollout and switch off new features with flags. If the defect is in the app binary, a fixed version is submitted on an expedited basis. A forced upgrade is only used with the agreement of the Head of Mobile Banking and with the status banner in place.
10. **Close the release.** Record the outcome, flag changes and any defects in the release log.

## Controls

- No release proceeds with a known high-severity accessibility or security defect.
- Features that change money movement are released behind flags and enabled separately.
- All steps and decisions are recorded in the release log and are available for audit.
- Releases are not made in freeze periods without Change Advisory Board approval.

## Records

The release log, test evidence, scan results, flag audit log and store submission records are kept under the *Records Management and Retention Policy*.
