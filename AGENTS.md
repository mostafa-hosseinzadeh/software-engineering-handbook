# Instructions for agents working in this repository

This repository is a handbook, not an application. Agents and humans follow the same guidance: read [`docs/v0.2.0/README.md`](docs/v0.2.0/README.md); there are no agent-only rules.

When editing the handbook:

- Change only the version folder you were asked to change; never rewrite a released version silently. Record changes in `docs/CHANGELOG.md`.
- Keep rule IDs stable and links relative.
- When a rule gains or changes a setting, update `settings.md`, the example JSON and the JSON schema of that version together.
- Keep content generic: no organization-specific names, systems, paths or private information.
- Commit in small, meaningful steps; run `git diff --check` and `git diff --cached --check` before each commit.
