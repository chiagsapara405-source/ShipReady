# Security Policy

ShipReady is a plain-text workflow specification and does not execute code by itself. However, AI agents may use tools or run commands while following its instructions.

## Safe use

- Review instructions before installing them into an agent with filesystem, terminal, browser, or deployment access.
- Do not place API keys, passwords, tokens, private URLs, or production data in skill files.
- Use isolated test data and test environments for destructive operations.
- Require explicit approval for production deployments, destructive database operations, payments, or irreversible actions.
- Verify agent-reported test results independently for high-risk systems.

## Reporting an issue

Open a GitHub issue for a non-sensitive documentation or workflow problem. For a security-sensitive issue, contact the repository maintainer privately through GitHub rather than publishing exploit details in a public issue.
