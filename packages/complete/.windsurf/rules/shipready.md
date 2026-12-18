# ShipReady workspace rule

# ShipReady — mandatory post-implementation QA

After every meaningful feature implementation, bug fix, UI/backend/database/API/auth/configuration/animation change, behavior-affecting refactor, or explicit QA/release-readiness request:

1. Load and follow the ShipReady skill at `.windsurf/skills/shipready/SKILL.md` (or the tool-native copy for your agent).
2. Inspect the project and define observable acceptance criteria before editing.
3. Implement the smallest complete change consistent with the existing architecture.
4. Run proportionate functional, integration, responsive, accessibility, and customer-journey checks using tools actually available.
5. Fix in-scope issues, rerun affected checks, and perform regression checks.
6. Provide the ShipReady completion report and an honest status.

Scale testing to risk: trivial text-only changes need a lightweight audit; authentication, permissions, payments, persistence, deletion, migrations, and core user journeys need deeper checks.

Never claim a test, browser inspection, mobile check, database verification, or successful outcome unless it was actually performed. Distinguish passed, failed, not run, blocked, and not applicable. Never mark work VERIFIED with a known P0/P1 issue. Preserve unrelated user changes and inspect git status/diffs before editing or reverting.

Full procedure: `.agents/skills/shipready/SKILL.md`.
