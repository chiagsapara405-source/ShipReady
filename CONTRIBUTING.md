# Contributing to ShipReady

Thanks for helping improve ShipReady. Contributions can include QA workflow improvements, clearer examples, bug fixes in installation instructions, and verified support for additional coding agents.

## Before opening a pull request

1. Search existing issues and pull requests.
2. Keep the core skill agent-neutral. Put platform-specific setup in `docs/` and `packages/complete/`.
3. Update the canonical source at `skills/shipready/SKILL.md` first.
4. If the skill changes, update `packages/core/SKILL.md` and all native copies in `packages/complete/`.
5. Verify the packaging script creates both ZIP files.
6. Include the platform/version and official documentation link when changing an agent-specific path or format.
7. Never include credentials, personal data, or proprietary project files.

## Adding a new agent

- Confirm its current official skill/rule discovery paths.
- Add the smallest native adapter possible.
- Keep the full QA procedure in the canonical `SKILL.md`.
- Document whether the path is native, shared, or a manual fallback.
- Do not claim automatic discovery unless verified.

## Pull request checklist

- [ ] The canonical skill remains agent-neutral.
- [ ] Platform-specific paths are supported by current documentation.
- [ ] README and installation docs are updated.
- [ ] Complete and core packages are regenerated.
- [ ] No secrets or unrelated files are included.
