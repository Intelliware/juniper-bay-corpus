---
title: "Digital Accessibility Testing"
id: sop-accessibility-testing
division: digital
classification: internal
doc_type: sop
owner: "Head of Design System and Accessibility"
version: "2.5"
effective: 2026-04-27
review: 2027-04-27
summary: "How teams test digital features against WCAG 2.2 AA, test with assistive technologies, rate defect severity and meet the accessibility gate before release."
systems: [design-system, gull, webbank]
policies: [accessibility-policy, digital-channel-standard, sdlc-standard]
related: [accessibility-policy, digital-design-system-and-accessibility-procedure, design-system-system-overview, sop-app-release, accessible-canada-act-compliance-mapping]
---

# Digital Accessibility Testing

## Purpose

This procedure sets out how Juniper Bay tests its digital products so that clients with disabilities can use them as easily as anyone else. It describes the checks against the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA, testing with assistive technologies, how defects are rated, and when a release may go ahead.

## Scope

New and changed screens, components and content in the Gull mobile app and the Shorefront web application, and in components published by the Spindrift design system. It applies to in-house work and to work by suppliers delivered into these products. Documents and statements are covered by the documented-content checks in the *Accessibility Plan and Progress Report*.

## Roles

| Role | Responsibility |
|---|---|
| Product Team Developer | Builds to the design system patterns, runs automated checks, fixes defects |
| Product Team Designer | Checks designs against contrast, target size, focus order and content guidance |
| Accessibility Specialist | Runs manual and assistive technology testing, rates defects, signs off |
| Accessibility Testing Panel | People with lived experience who test releases with their own devices and settings |
| QA Lead | Includes accessibility cases in regression packs |
| Head of Design System and Accessibility | Owns the standard, decides on accepted exceptions |
| Release Manager | Applies the gate to the release |

## Trigger and frequency

Testing starts at design review, repeats at build, and is completed before each release. Panel testing is held for each major feature and at least twice a year for the core client journeys. A full audit of the core journeys is run every year.

## Before you start

You need the design files, the build in a test environment, and the accessibility test plan template. The tool set is in the Spindrift accessibility guide: automated scanners, a screen reader for each platform, screen magnification, voice control, and switch control.

## Procedure

1. **Check the design.** The designer checks contrast ratios, touch target size, text resizing to 200 percent, focus order, error messages, and that meaning is never conveyed by colour alone. The Accessibility Specialist reviews designs of new patterns.
2. **Use the design system.** The developer uses Spindrift components, which have accessibility built in. A custom component needs a short review by the Accessibility Specialist before build.
3. **Run automated checks.** The pipeline in Shipwright runs the scanner on every build. Failures at critical level fail the build. Automated tools find only part of the problems, so they do not replace the following steps.
4. **Test by keyboard and focus.** The tester navigates the feature using only a keyboard or an external switch, confirming a visible focus, a logical order and no traps.
5. **Test with screen readers.** The Accessibility Specialist completes the key tasks with the screen reader on iOS and Android for Gull, and on at least two browser and screen reader pairs for Shorefront. Labels, headings, roles, states and announcements of dynamic content are checked.
6. **Test display settings.** Check large text, bold text, reduced motion, high contrast, dark mode, zoom to 400 percent on the web, and orientation.
7. **Test other input and cognitive aspects.** Check voice control, timeouts that give enough time or a way to extend, clear error recovery, and plain language of instructions.
8. **Run panel testing when required.** The Accessibility Testing Panel works through scripted tasks and gives feedback. Findings are recorded with the participant's agreement.
9. **Rate each defect.** Severity 1: the client cannot complete a core task, such as signing in, paying a bill or sending an e-Transfer. Severity 2: the task is possible but with great difficulty or a workaround. Severity 3: an inconvenience or a non-core screen. Severity 4: a best-practice improvement.
10. **Fix and retest.** Developers fix defects. The Accessibility Specialist retests fixes for severities 1 and 2 before closing them.
11. **Apply the release gate.** A release may not proceed with any open severity 1 defect, or a severity 2 defect on a core journey, unless the Head of Design System and Accessibility accepts a documented exception with a fix date no later than the next release. The Accessibility Specialist records pass or fail on the release record used in *Mobile App Release and Staged Rollout*.
12. **Record and report.** The Accessibility Specialist logs results in the accessibility defect tracker and publishes the monthly summary to the Digital Council.

## Controls

- Sign-off is required for every release and is recorded.
- Exceptions are time-limited, reviewed by the Head of Design System and Accessibility and reported to the Digital Council.
- Defects found in production by clients are logged with the original release and fixed under the severity timelines.
- Calibration of testers each quarter on the same sample screens.

## Exceptions and escalation

A defect found after release is raised with the Release Manager and the product owner, who agree a fix date within one business day: severity 1 within five business days, severity 2 in the next release. Disagreement about a rating goes to the Head of Design System and Accessibility, whose decision is final. Complaints about accessibility are passed to the *Complaint Handling and Escalation* process, and to the accessibility feedback process required by the Accessible Canada Act.

## Records

Test plans, results, defect records, panel feedback and exception approvals are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Severity 1 defects fixed within five business days.
- Share of releases passing the gate at the first attempt.
- Panel sessions held against plan.
- Number of open exceptions and their age.

## Related documents

*Accessibility Policy*; *Mobile App Release and Staged Rollout*; *Spindrift System Overview*; *Accessible Canada Act Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-05-12 | Moved to WCAG 2.2 AA | Head of Design System and Accessibility |
| 2.3 | 2025-12-15 | Panel testing and severity scale updated | Head of Design System and Accessibility |
| 2.5 | 2026-04-27 | Gate rule for core journeys added | Head of Design System and Accessibility |
