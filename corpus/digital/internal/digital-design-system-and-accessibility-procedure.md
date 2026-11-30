---
title: "Spindrift Component Accessibility Review Procedure"
id: digital-design-system-and-accessibility-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Design System and Accessibility"
version: "1.8"
effective: 2026-08-10
review: 2027-08-10
summary: "How the Design System and Accessibility unit reviews a new or changed Spindrift component for accessibility before release."
systems: [design-system]
policies: [digital-channel-standard, accessibility-policy]
related: [design-system-system-overview, digital-design-system-and-accessibility-overview, accessibility-digital, gull-runbook]
---

# Spindrift Component Accessibility Review Procedure

## Purpose

Every component released in Spindrift must work for clients who use keyboards, screen readers, magnification, voice control, high contrast and reduced motion. This procedure describes the review a component passes before release. It supports the *Digital Channel Security and Accessibility Standard* and the *Accessibility Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Component author | Builds the component, documentation and tests |
| Accessibility engineer | Reviews the component and runs the manual test |
| Design reviewer | Checks the component against the visual and content standards |
| Head of Design System and Accessibility | Approves releases and any exception |

## Steps

1. **Propose the component** with a use case and a design. Where an existing component could do the job, the proposal is declined.
2. **Specify the behaviour:** roles, names and states exposed to assistive technology, keyboard operation, focus order, and how the component behaves when text is enlarged or the screen is narrow.
3. **Build with tests.** The author writes unit tests, visual regression tests and automated accessibility checks for contrast and labels.
4. **Run the automated pipeline.** The component must pass all checks before review.
5. **Manual test with assistive technology.** The accessibility engineer tests with screen readers on iOS, Android and the main desktop browsers, with keyboard only, with 200 percent text size and with reduced motion enabled. Findings are logged with severity.
6. **Design and content review.** The design reviewer checks tokens, spacing, error messages and plain language.
7. **Fix and re-test.** All high and medium findings are fixed before release. Low findings are logged with a due date.
8. **Document.** The release note, usage guidance and accessibility notes are published on the documentation site.
9. **Release.** The component ships in the monthly release; channels adopt it on their own schedule within the deprecation window.
10. **Monitor.** Defects and feedback are linked to the component for the next review.

## Controls

- No component ships with a known high-severity accessibility defect.
- Exceptions are written, time-limited and approved by the Head of Design System and Accessibility, and reported to the Digital Product Council.
- Test evidence is attached to each release.

## Records

Component specifications, test evidence, findings and exceptions are retained under the *Records Management and Retention Policy*.
