---
title: "Mobile App Release and Staged Rollout"
id: sop-app-release
division: digital
classification: internal
doc_type: sop
owner: "Head of Mobile Banking"
version: "3.0"
effective: 2026-07-06
review: 2027-07-06
summary: "How a Gull release moves from release candidate through accessibility and security sign-off, store submission, staged rollout, crash monitoring and rollback."
systems: [gull, devops]
products: [mobile-app]
policies: [change-mgmt-standard, sdlc-standard, digital-channel-standard, accessibility-policy]
refers_to: [digital-adoption-metrics, digital-adoption-metrics-parameters]
related: [gull-runbook, gull-recovery-plan, sop-accessibility-testing, digital-mobile-banking-procedure, mobile-app-operating-guide]
---

# Mobile App Release and Staged Rollout

## Purpose

This procedure describes how a new version of the Juniper Bay mobile app is released to clients on iOS and Android with checks at each stage and a clear way back if something goes wrong. It makes sure that no release reaches all clients before it has been seen working with a small group.

## Scope

Scheduled releases, hotfixes and feature-flag changes of the Gull app. It covers the app binaries and the feature flags that ship with them. Server-side changes made through Causeway follow the normal change process and are only referenced here when they travel with a release.

## Roles

| Role | Responsibility |
|---|---|
| Release Manager | Owns the release calendar, runs the checklist, controls rollout |
| Mobile Engineering Lead | Confirms the build, signs off code readiness, leads rollback |
| QA Lead | Confirms regression and device-matrix results |
| Accessibility Specialist | Signs off the accessibility test results |
| Application Security Lead | Signs off the security review and the scan results |
| Head of Mobile Banking | Approves the release and any rollout pause or acceleration |
| Contact Centre Digital Support Lead | Informed of release notes and prepares agents |
| Change Advisory Board (CAB) | Approves the change record for scheduled releases |

## Trigger and frequency

Scheduled releases go out every two weeks, on Tuesday after the CAB meeting. Hotfixes are released when a defect with client impact is confirmed. Code freeze for a scheduled release is Thursday 17:00 ET of the week before.

## Before you start

You need the release candidate built in Shipwright, a change record in the change management tool, and the release checklist for the current version. The checklist template is stored in the Gull release repository.

## Procedure

1. **Open the release record.** The Release Manager creates the change record, lists the included work and links the test evidence. Include the feature flags and the server-side dependencies.
2. **Build the release candidate.** The Mobile Engineering Lead tags the code, and Shipwright builds signed binaries and runs the unit and integration test suites. The pipeline fails if the dependency scan or secret scan raises a high finding.
3. **Run regression and device tests.** QA runs the regression pack on the device matrix, covering the most-used devices and operating system versions in the previous month's analytics. Open defects are triaged with the Release Manager.
4. **Complete accessibility sign-off.** The Accessibility Specialist confirms that the checks in *Digital Accessibility Testing* have been run for new or changed screens, that no blocking defect is open, and that the result is on the record.
5. **Complete security sign-off.** The Application Security Lead confirms that static and dynamic testing is complete, that any change to authentication or storage has been reviewed, and that findings are closed or formally accepted under the *Digital Channel Security and Accessibility Standard*.
6. **Hold the go/no-go.** The Release Manager convenes the go/no-go on Monday. The Head of Mobile Banking approves, or defers, and the CAB approves the change record.
7. **Submit to the stores.** On approval, the Release Manager submits the app to the app stores with the release notes. The release is set to manual release, so Juniper Bay controls when it becomes available.
8. **Release to staff.** First release the build to staff through the internal beta channel, for one business day, and review the crash and feedback reports.
9. **Run the staged rollout.** Increase availability in stages of 1%, 5%, 20%, 50% and 100% of eligible clients. Each stage is held for at least one business day, and the Release Manager checks the gates before each increase.
10. **Check the gates.** Before each increase, the Release Manager confirms that the crash-free session rate and the login success rate are within the release gates in the *Gull Operations Runbook*, that no severity 1 or 2 defect is open, and that complaint and app-review volumes are normal.
11. **Pause or roll back.** If a gate fails, the Release Manager pauses the rollout at once and informs the Mobile Engineering Lead. The Lead decides within 60 minutes whether to fix forward, disable the feature by a flag, halt distribution, or issue a hotfix. Where the app cannot be recalled from devices, use the kill switch for the affected feature, and consider a forced-upgrade message only with the approval of the Head of Mobile Banking.
12. **Close the release.** At 100%, the Release Manager records the final gate results, closes the change record, and shares an adoption snapshot using the measures in *Digital Adoption and Engagement Measures*.

## Controls

- No release proceeds without both the accessibility and the security sign-off recorded.
- Four-eyes approval on the store submission: the Release Manager submits, and the Mobile Engineering Lead verifies the binary hash.
- Staged rollout cannot move forward without a recorded gate check.
- Hotfixes still need security and accessibility checks on the changed areas, but the go/no-go is made by the Head of Mobile Banking and the Mobile Engineering Lead without waiting for the CAB, with the record completed after release.

## Exceptions and escalation

A rollback that cannot restore normal service quickly is declared a major incident under *Major Incident Management*, and the recovery expectations for the app in the *Gull Disaster Recovery and Resilience Plan* apply. The Chief Digital Officer is informed of any release paused for more than one business day, or of any client-facing outage caused by a release.

## Records

Release record, checklists, test evidence, sign-offs and gate results are kept in the change management tool and the Gull release repository under the *Records Management and Retention Policy*.

## Service levels and measures

- Scheduled releases completed to 100% within ten business days of the store submission.
- Rollbacks and paused rollouts as a share of releases.
- Defects found after release per release.
- Share of releases that passed accessibility and security sign-off at the first attempt.

## Related documents

*Digital Accessibility Testing*; *Digital Adoption and Engagement Measures: Parameter Schedule*; *Gull Operations Runbook*; *Gull Disaster Recovery and Resilience Plan*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-04-07 | Staged rollout stages defined | Head of Mobile Banking |
| 2.6 | 2026-01-12 | Added internal beta channel and kill switch guidance | Head of Mobile Banking |
| 3.0 | 2026-07-06 | Fortnightly cadence; hotfix path clarified | Head of Mobile Banking |
