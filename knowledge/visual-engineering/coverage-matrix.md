# Risk-based coverage matrix

| Scope | Representative observations | Additional verification outside Visual Engineering |
|---|---|---|
| Local reversible | Affected screen/variant at relevant viewport; before/after; primary interaction | Existing test suite; focus/keyboard if control changed |
| Shared component | Built Storybook stories for affected states, long content, affected themes and representative consumers | Storybook interaction/a11y tests; component API compatibility |
| Workflow | Start, action, pending, result, failure/recovery, relevant device sizes | E2E persistence, backend semantics, keyboard, user research |
| Design System | Compare shared semantic roles across multiple routes, contexts and component states | Token graph, Figma mapping, lifecycle, migration, consumer regressions |
| Mobile native | Actual iOS/Android simulator or device, OS version, orientation, Dynamic Type/text scale, VoiceOver/TalkBack, offline and lifecycle | Xcode/Android tools, Maestro/Detox/framework testing; do not count CSS screenshots as native evidence |
| Whole-product audit | Inventory every screen, sub-screen and meaningful state; record observed viewport/theme/context and findings or an explicit no-finding decision for each | Functional journeys, browser/keyboard/zoom checks and real-device or user evidence where required; unobserved cells remain UNVERIFIED |

Select at least the widths needed by the approved plan. Include mobile, tablet or intermediate layout transitions and desktop when the task calls for them; test overflow, zoom/reflow, long labels, RTL, focus, reduced motion and preference changes where appropriate. Visual Engineering samples Chromium viewports and declared media preferences, not real devices, browser interoperability, text zoom, exhaustive layout states, native gestures or accessibility conformance. For complex apps use project Playwright/browser test suites with fixtures and role-based assertions. For Storybook use explicit iframe routes from the installed version, checked against index, rather than guessing IDs. Do not start public or authenticated remote browsing with the local runner. Mark unavailable checks UNVERIFIED and explain.
