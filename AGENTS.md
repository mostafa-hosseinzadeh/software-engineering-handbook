# Instructions for agents working in this repository

This repository is a handbook, not an application. Agents and humans follow the same guidance: read [`docs/v0/README.md`](docs/v0/README.md); there are no agent-only rules.

When editing the handbook:

- Keep one folder per major version (`docs/v0/` for 0.x). Edit the current major version's folder in place; do not create folders for minor or patch releases. Create `docs/v1/` only when the maintainer releases 1.0.0, and then leave `docs/v0/` unchanged.
- Record every change under **Unreleased** in `docs/CHANGELOG.md`.
- After changing rules, settings, task cards or the review checklist, or adding, renaming or removing a page, run `python3 tools/handbook.py generate`, then `python3 tools/handbook.py check`, and commit the generated pages with the change.
- Before releasing, ask the maintainer which part of the version number changes (major, minor or patch). Do not choose it yourself. Then move the Unreleased entries under the new version and update the version shown in the version README, `docs/index.md`, the root `README.md` and both settings examples.
- Keep links relative.
- Before 1.0.0, do not keep backward compatibility: rename, renumber, move or remove rules, settings and pages when it makes the handbook better, without migration notes or "moved" stubs; update every reference in the same change. From 1.0.0, rule IDs and settings are stable within a major version. Only the maintainer decides when 1.0.0 is released.
- When a rule gains or changes a setting, update `settings.md`, the example JSON and the JSON schema together.
- Keep content generic: no organization-specific names, systems, paths or private information.
- Commit in small, meaningful steps; run `git diff --check` and `git diff --cached --check` before each commit.
