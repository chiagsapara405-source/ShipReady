# ShipReady

**A reusable quality-assurance skill and installer for AI coding agents.**

ShipReady tells an AI coding agent what to do *after it writes code*: verify real behavior, test end-to-end flows, inspect UI/UX, simulate customer journeys, fix issues, and report honestly what was and was not verified.

> **Core principle:** Do not ship code. Ship verified experiences.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-2.1.0-informational.svg)](CHANGELOG.md)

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

## Install ShipReady

**Global installation is the default.** It makes ShipReady reusable across projects for agents that support a shared or user-level skill directory. Project-level installation is available when you want the skill limited to one repository.

### Option 1: Universal AI installer prompt

Open [install/UNIVERSAL_INSTALL_PROMPT.md](install/UNIVERSAL_INSTALL_PROMPT.md), copy the prompt, and paste it into your AI coding agent. The agent detects its environment, selects a documented installation location, installs ShipReady, and verifies discovery.

This requires the agent to have filesystem and network access. It must distinguish local installation from temporary cloud workspace installation.

### Option 2: Python installer

Requires Python 3.9+ and network access. Uses only the Python standard library.

Global (default):

```bash
python scripts/install_shipready.py
```

Project-level (optional):

```bash
python scripts/install_shipready.py --scope project
```

Preview without writing:

```bash
python scripts/install_shipready.py --dry-run
```

See [installation details](docs/installation.md) and [installer documentation](install/README.md).

### Option 3: Skills CLI (third-party)

From your project directory:

```bash
npx skills add chiagsapara405-source/ShipReady
```

Choose ShipReady and target agent(s) if prompted. This is a community installer, not an official installer for every agent.

## Packages and downloads

| Package | What you get | Best for |
|---|---|---|
| **Complete Package** | Skill plus platform-specific project rules and native skill copies | Ready-to-copy setup |
| **Core Skill** | One portable SKILL.md file | Custom agent configuration |
| **Installer Package** | Universal prompt, Python installer, and installation guide | Reusable installation |

- [Complete Package ZIP](https://github.com/chiagsapara405-source/ShipReady/releases/latest/download/ShipReady-Complete-Package.zip)
- [Core Skill ZIP](https://github.com/chiagsapara405-source/ShipReady/releases/latest/download/ShipReady-Core-Skill.zip)
- [Installer Package ZIP](https://github.com/chiagsapara405-source/ShipReady/releases/latest/download/ShipReady-Installer-Package.zip)

Release ZIPs are generated when a version tag is published. To build locally:

```bash
python scripts/build_packages.py
```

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
| Other agents | `skills/shipready/` source copy | Follow documented skill discovery |

**Compatibility note:** skill discovery and rule loading differ by product, client, and version. Included files are platform-specific starting points, not a guarantee that every client automatically loads every path. Verify discovery after installation.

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

## Verification statuses

- **VERIFIED** — applicable risk-appropriate checks were executed and passed; no known P0/P1 issues remain.
- **PARTIALLY VERIFIED** — tested areas passed, but material checks were not run or remain uncertain.
- **BLOCKED** — implementation or verification is blocked by missing access, environment, approval, or dependency.
- **FAILED** — a critical acceptance criterion failed or a P0/P1 issue remains.

A passing build is not proof that a feature works. ShipReady cannot create browser access, credentials, a running server, database permissions, or device emulators the agent does not have. It must disclose limitations rather than invent test results.

## Repository layout

```text
ShipReady/
├── install/                 # Universal installer prompt and guide
├── scripts/                 # Installer and package builder
├── skills/shipready/        # Canonical QA skill
├── packages/                # Core and complete agent packages
├── docs/
└── README.md
```

## Contributing

Issues, corrections to platform-specific installation paths, and workflow improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

ShipReady is released under the [MIT License](LICENSE).

## Author

Created by [@chiagsapara405-source](https://github.com/chiagsapara405-source).
