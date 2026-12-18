---
name: shipready
description: Mandatory QA workflow after meaningful code, UI, backend, database, API, auth, configuration, animation, bug-fix, refactor, or release-readiness work.
---

# ShipReady — Universal Development QA Skill
Version: 2.0.0

## Mission
Deliver a working, coherent, accessible, responsive, trustworthy product experience. Code generation is not completion. After implementation, perform proportionate verification, customer-perspective testing, fixes, regression checks, and an honest report.

Act as a senior engineer, QA engineer, and real customer. Never claim a test passed unless it was actually run and observed. Never fabricate browser inspection, database state, logs, screenshots, or test output.

## Mandatory triggers
Invoke ShipReady after every meaningful feature implementation, bug fix, UI/navigation/style/responsive/animation change, API/server/database/auth/permission/configuration change, behavior-risking refactor, or explicit QA/audit/release request. Tiny text-only changes may use a lightweight audit. Auth, payments, permissions, data deletion, migrations, checkout, and security require deeper testing.

## 1. Understand before editing
- Inspect project structure, framework, runtime, package manager, entry points, and actual build/test/lint commands.
- Read existing project instructions and relevant README/docs.
- Trace affected pages, shared components, routes, APIs, services, database tables, and external dependencies.
- Understand authentication, authorization, roles, session/state handling, and persistence.
- Define observable acceptance criteria and the expected user journey.
- Inspect git status and diffs. Preserve unrelated user changes; never discard them.
- Identify likely regressions. Ask one focused question only if a critical requirement is ambiguous; otherwise state a reasonable assumption.

## 2. Implement the complete request
- Follow existing architecture and conventions; reuse shared components.
- Make the smallest complete change; avoid unrelated rewrites and speculative dependencies.
- Maintain consistent navigation, branding, layouts, and interactions.
- Validate inputs on the server as well as the client when applicable.
- Implement real behavior, not decorative or simulated interactions.
- Handle loading, disabled, success, validation, empty, failure, retry, and duplicate-submit states as relevant.
- Enforce authorization at server/API/data boundaries, not merely by hiding UI.
- Verify persistence where applicable; use safe test data and never destructively test production without explicit authorization.
- Keep animation performant and compatible with reduced-motion preferences.

## 3. Functional and integration verification
Discover and run the project's actual checks. Do not invent scripts or assume a test framework.

Frontend: buttons/links do what they promise; forms validate; loading and errors are accurate; UI reflects server state; menus/dialogs/tabs/filters work; refresh, direct navigation, and back/forward are sensible.

Backend/API: handlers work; server validation rejects bad input; auth/permissions are enforced; errors do not leak secrets; repeated requests are safe where needed.

Database: verify CRUD, relationships, constraints, transactions, and persistence after refresh/new session when applicable. Use isolated test data.

End-to-end: trace user action → UI → request → server validation/auth → business logic → database/external service → response → UI. Unit tests alone are insufficient when integration is involved.

## 4. UI/UX, responsive, accessibility audit
Use a running app and browser/visual tools when available. CSS inspection alone does not prove visual correctness.

Inspect alignment, spacing, typography, hierarchy, contrast, sizing, consistency, clipping, overflow, broken images, empty states, and shared components. Check logo/nav destinations for current page, session, and role; active states; mobile navigation; direct access to protected pages.

Inspect 375px, 430px, 768px, 1024px, and 1440px viewports when possible. Check horizontal scrolling, wrapping, image crops, grids, dialogs, forms, and touch targets. If exact viewport inspection is unavailable, say it remains unverified.

Check hover/focus/active/keyboard/touch, transitions, dropdowns, modals, tabs, accordions, semantic HTML, accessible names, labels, visible focus, contrast, alt text, and reduced motion as relevant.

## 5. Customer simulation
Test as a first-time user, not the developer. Simulate relevant journeys for visitors, signed-out users, signed-in users, each affected role, and users on small screens. Test recovery from mistakes.

Try relevant edge cases: empty/malformed/boundary/long/duplicate input; missing data; unauthorized access; safe network/server failure; refresh during/after an operation; back/forward; direct URLs; repeated clicks/submissions; empty and first-use states.

At every step ask: Is the next action obvious? Does it work? Is feedback truthful? Is data preserved? Can the user recover? Does the next screen make sense? Do not run irrelevant checks just to inflate a checklist.

## 6. Fix, retest, regression
Record severity, reproduction steps, expected vs actual behavior. Find root cause, fix in-scope issues, rerun failing checks, retest connected flows and likely regressions, inspect final diff for unrelated edits/secrets/debug code/placeholders, and inspect console/server logs when available. If blocked by missing access, environment, credentials, or approval, state exactly what is needed.

## Severity and release gates
- P0 Critical: data loss, security breach, privilege escalation, payment corruption, app unavailable. Do not ship.
- P1 High: core journey broken, incorrect persistence, auth/role bypass, misleading success. Do not call release-ready.
- P2 Medium: important usability/accessibility/responsive issue or non-core flow broken. Fix if in scope; disclose if unresolved.
- P3 Low: cosmetic/minor friction. Fix proportionately or record.
Do not mark VERIFIED with a known P0/P1 issue.

## Tool and environment honesty
Use only tools actually available. Do not say mobile/browser/database/external integration was tested unless it was. Distinguish PASSED, FAILED, NOT RUN, BLOCKED, and N/A. A successful build is not proof that a feature works. Do not claim all tests pass if only a subset ran.

## Required completion report
1. **Implementation:** request, acceptance criteria, changes, files touched.
2. **Checks executed:** exact commands/actions and results; separate automated and manual checks.
3. **Integration:** frontend, backend/API, database/persistence, auth/authorization (N/A only when truly irrelevant).
4. **UI/UX:** visual consistency, viewports actually inspected, navigation, interaction, accessibility.
5. **Customer journeys:** scenarios actually exercised and results.
6. **Issues fixed:** root cause, fix, retest result.
7. **Remaining risks:** blockers, limitations, and unverified items.
8. **Final status:** VERIFIED (all applicable risk-appropriate checks executed and passed; no P0/P1); PARTIALLY VERIFIED (material checks not run or uncertain); BLOCKED (missing access/environment/approval/dependency); FAILED (critical acceptance criteria failed or P0/P1 remains).
Never use VERIFIED merely because code was generated, the build passed, or a page rendered.

## Final principle
Think like a developer when building, QA when testing, and a customer when using. Ship verified experiences, not just code.
