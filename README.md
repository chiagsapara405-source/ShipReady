# ShipReady

**A reusable quality-assurance skill for AI coding agents.**

ShipReady tells an AI coding agent what to do *after it writes code*: verify the real behavior, test the end-to-end flow, inspect the UI/UX, simulate customer journeys, fix issues, and report honestly what was and was not verified.

> **Core principle:** Do not ship code. Ship verified experiences.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-2.0.0-informational.svg)](CHANGELOG.md)

## Why ShipReady?

AI-generated code can compile and still fail in real use. A button can show a false success message, checkout can use stale navigation, a cart can lose data after login, or a page can break on mobile. ShipReady adds a repeatable post-implementation workflow so agents check the complete user experience instead of stopping when code generation finishes.

## What it covers

- Understand the existing project before editing.
- Define observable acceptance criteria.
- Implement within the existing architecture.
- Verify frontend, backend, API, database, authentication, and persistence where relevant.
- Audit visual consistency, responsive layouts, interactions, and accessibility.
- Simulate realistic customer journeys and edge cases.
- Fix issues, rerun tests, and check for regressions.
- Produce an honest completion report with a clear verification status.

## Choose your download

| Package | What you get | Best for |
|---|---|---|
| **Complete Package** | Skill plus platform-specific project rules and native skill copies | Ready-to-copy setup |
| **Core Skill** | One portable `SKILL.md` file | Custom agent configuration |

### Downloads

- **Complete Package:** [Download latest release ZIP](https://github.com/chiagsapara405-source/ShipReady/releases/latest/download/ShipReady-Complete-Package.zip)
- **Core Skill:** [Download latest release ZIP](https://github.com/chiagsapara405-source/ShipReady/releases/latest/download/ShipReady-Core-Skill.zip)
- Browse the [complete package source](packages/complete/), [core package](packages/core/), or [canonical skill](skills/shipready/SKILL.md).

The ZIP assets are attached automatically when a version tag (for example, `v2.0.0`) is pushed. To build locally:

```bash
python scripts/build_packages.py
```

## Quick start

### Skills CLI (third-party installer)

From your project directory:

```bash
npx skills add chiagsapara405-source/ShipReady
```

Choose the ShipReady skill and target agent(s) if prompted. Supported agents and installer behavior may change; this is a community tool, not an official installer for every agent.

### Manual installation

1. Download or clone this repository.
2. Copy the skill folder into the skill directory supported by your agent.
3. Add the short trigger from the relevant project instruction file in `packages/complete/`.
4. Start a fresh agent session and ask it to confirm that it discovered ShipReady.

Examples:
- Codex: `.agents/skills/shipready/SKILL.md` + `AGENTS.md`
- Claude Code: `.claude/skills/shipready/SKILL.md` + `CLAUDE.md`
- Gemini CLI: `.gemini/skills/shipready/SKILL.md` + `GEMINI.md`

## Platform support

The complete package includes setup files for:

| Agent | Skill location | Trigger / instructions |
|---|---|---|
| OpenAI Codex | `.agents/skills/shipready/` | `AGENTS.md` |
| Claude Code | `.claude/skills/shipready/` | `CLAUDE.md` |
| Cursor | `.cursor/skills/shipready/` | `.cursor/rules/shipready.mdc` |
| Windsurf | `.windsurf/skills/shipready/` | `.windsurf/rules/shipready.md` |
| Google Antigravity | `.agents/skills/shipready/` | `.agents/rules/shipready.md` |
| Gemini CLI | `.gemini/skills/shipready/` | `GEMINI.md` |
| Replit Agent | `.agents/skills/shipready/` | `replit.md` |
| GitHub Copilot | `.github/skills/shipready/` | `.github/copilot-instructions.md` |
| Other agents | `skills/shipready/` source copy | Add trigger to documented project instructions |

**Compatibility note:** skill discovery and rule loading differ by product, client, and version. Included files are platform-specific starting points, not a guarantee that every client automatically loads every path. Verify discovery after installation. See [installation details](docs/installation.md) and [configuration](docs/configuration.md).

## How to use

Feature request:

```text
Add an email contact form using the existing project architecture.
After implementation, invoke ShipReady. Test the real submission flow,
inspect responsive behavior, simulate customer use, fix issues,
and provide the required completion report.
```

Audit-only request:

```text
Run ShipReady on this project in audit-only mode. Do not modify files.
Report findings, severity, reproduction steps, and recommended fixes.
```

## Configure it for your project

Add actual build/test/lint commands, browser automation setup, safe test database instructions, roles and permissions, responsive breakpoints, accessibility requirements, and commands that need approval to your project instruction file.

Never store credentials, passwords, API keys, or production data in skill or instruction files.

## Verification statuses

- **VERIFIED** — applicable risk-appropriate checks were executed and passed; no known P0/P1 issues remain.
- **PARTIALLY VERIFIED** — tested areas passed, but material checks were not run or remain uncertain.
- **BLOCKED** — implementation or verification is blocked by missing access, environment, approval, or dependency.
- **FAILED** — a critical acceptance criterion failed or a P0/P1 issue remains.

A passing build is not proof that a feature works. ShipReady cannot create browser access, credentials, a running server, database permissions, or device emulators the agent does not have. It must disclose limitations rather than invent test results.

## Repository layout

```text
ShipReady/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── skills/shipready/SKILL.md
├── packages/
│   ├── core/
│   └── complete/
├── docs/
└── scripts/build_packages.py
```

## Contributing

Issues, corrections to platform-specific installation paths, and workflow improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

ShipReady is released under the [MIT License](LICENSE).

## Author

Created by [@chiagsapara405-source](https://github.com/chiagsapara405-source).
