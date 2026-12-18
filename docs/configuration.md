# Configuration

ShipReady works without project-specific configuration, but testing improves when the agent knows the actual commands and environments. Add these to your project's instruction file:

- Package manager and runtime version.
- Install, dev, build, lint, type-check, unit-test, and integration-test commands.
- Browser automation commands and supported browsers.
- Test database name and safe reset/seed procedure.
- User roles and test accounts (never store real passwords in the repository).
- Required viewport sizes and accessibility checks.
- Commands requiring approval, especially production or destructive operations.

Do not write credentials or secrets in these files. Use environment variables or the platform's secret manager.
