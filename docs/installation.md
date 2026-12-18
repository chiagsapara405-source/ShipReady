# Installation details

ShipReady supports user-level/global installation and optional project-level installation.

## Recommended: global installation

For Codex and other agents that support the shared Agent Skills convention, the default destination is:

```text
~/.agents/skills/shipready/SKILL.md
```

From a ShipReady checkout:

```bash
python scripts/install_shipready.py
```

The installer downloads the official GitHub main-branch archive by default, validates the ZIP, checks for the canonical SKILL.md, and safely backs up an existing installation before replacing it. It uses only the Python standard library.

## Universal installer prompt

For AI agents that can access the filesystem and network, use [the Universal Installer Prompt](../install/UNIVERSAL_INSTALL_PROMPT.md). Global is the default; the prompt instructs the agent to detect the product's native user-level skill location, install, and verify discovery.

Do not assume every agent discovers skills from ~/.agents/skills/. Some products require vendor-specific user-level paths or additional instruction files. Confirm current product documentation and actual discovery.

## Optional project installation

From a ShipReady checkout:

```bash
python scripts/install_shipready.py --scope project
```

For another project root:

```bash
python scripts/install_shipready.py --scope project --project-dir /path/to/project
```

For Codex, this places the skill at <project>/.agents/skills/shipready/. Merge the ShipReady trigger into the project's existing AGENTS.md; do not replace existing project instructions.

## Advanced options

Preview without writing:

```bash
python scripts/install_shipready.py --dry-run
```

Use an existing local checkout:

```bash
python scripts/install_shipready.py --source-dir /path/to/ShipReady
```

Override the parent directory when official agent documentation specifies a different user-level skill path:

```bash
python scripts/install_shipready.py --target-dir /documented/user/skills
```

The script creates a shipready/ child in the selected parent directory. Verify that the target agent discovers that location.

## Verification

1. Confirm the reported destination contains SKILL.md.
2. Read the installed file and confirm its YAML front matter identifies name: shipready.
3. Reload/restart the agent if required.
4. Ask the agent to list discovered skills and confirm the exact path.
5. Run a small audit-only request.

A copied file alone does not prove the agent has discovered or activated the skill.

## Cloud environments

A temporary cloud workspace is not the user's local computer or a persistent account-wide skill store. If no persistent user-level cloud mechanism is documented, use repository-level installation and state that its availability is limited to tasks using that repository. Never claim cloud-global installation without verification.

## Reverting

Remove only the ShipReady skill directory from the reported destination. Inspect any timestamped backup before deleting it. If you added a marked ShipReady section to an existing instruction file, remove only that section.
