# ShipReady installation toolkit

ShipReady provides three installation paths:

1. **Universal AI prompt** — ask an AI coding agent to detect its environment and install ShipReady using the agent's supported skill mechanism.
2. **Python installer** — installs to the shared Agent Skills directory. This is a native global location for Codex and other agents that support the Agent Skills convention.
3. **Manual / vendor-specific installation** — use the agent's documented user-level skill directory when it does not discover `~/.agents/skills/`.

## Recommended: universal prompt

Open [UNIVERSAL_INSTALL_PROMPT.md](UNIVERSAL_INSTALL_PROMPT.md), copy the prompt, and paste it into the coding agent. Global installation is the default. The agent must verify its own discovery behavior and must not claim cloud-wide availability from a temporary workspace install.

## Python installer

Requires Python 3.9+ and network access to GitHub.

Global installation (default):

```bash
python scripts/install_shipready.py
```

Project installation:

```bash
python scripts/install_shipready.py --scope project
```

Choose a project root explicitly:

```bash
python scripts/install_shipready.py --scope project --project-dir /path/to/project
```

Install a specific checked-out source tree without downloading:

```bash
python scripts/install_shipready.py --source-dir /path/to/ShipReady
```

Preview changes without writing:

```bash
python scripts/install_shipready.py --dry-run
```

The script installs the canonical skill at:

- Global: `~/.agents/skills/shipready/`
- Project: `<project>/.agents/skills/shipready/`

It backs up an existing destination before updating it. It does not modify global instruction files or vendor-specific configuration. Use the universal prompt or the relevant platform guide for that additional integration.

## Agent compatibility

The shared `~/.agents/skills/` location is intended for Codex and agents that implement the shared Agent Skills discovery convention. Other products may use their own user-level skill locations or may not support global skills in every client. Do not assume that copying to the shared directory makes a skill visible to every agent.

For vendor-specific agents, ask the agent to inspect its current official documentation and install into its native user-level skill directory. If a cloud product has no persistent user-level skill directory, use a repository-level skill or supported setup mechanism and describe the narrower scope accurately.

## Safety and updates

- The installer downloads only from the official ShipReady GitHub repository.
- Existing installations are backed up before replacement.
- Unrelated configuration and instruction files are not edited.
- The installer does not run project code, install dependencies, or execute the skill.
- Review the destination and backup before manually removing old copies.
