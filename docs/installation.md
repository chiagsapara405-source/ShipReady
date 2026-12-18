# Installation details

The root README contains the quick start and platform matrix.

## Project installation

1. Choose the platform folder(s) from `packages/complete/`.
2. Copy only the files for the agent(s) you use into your project root.
3. Merge the ShipReady trigger into existing instruction files; do not replace project-specific instructions.
4. Start a new agent session.
5. Ask the agent to list discovered instruction files and skills and confirm the exact ShipReady path.
6. Run an audit-only request to see which checks the environment can execute.

## Global installation

Copy only the skill folder into the user-level skill directory documented by your agent. Global locations vary by platform, client, and operating system. Project-level rules should generally remain in the project.

## Reverting

Remove the copied ShipReady skill directory and its dedicated rule file. If you appended the trigger to an existing instruction file, remove only the ShipReady section and preserve the rest.
