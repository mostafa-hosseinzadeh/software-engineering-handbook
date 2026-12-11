# Codex

Codex reads `AGENTS.md` natively, at user level and along the path from the repository root to the working folder, and supports skills.

## User level: every project

Add the [user-level instructions](../user-level-setup.md#2-add-user-level-instructions-to-each-tool) to `~/.codex/AGENTS.md` (or `AGENTS.md` in the folder `CODEX_HOME` points to). Keep personal preferences there and team rules in the repository, as Codex's own documentation advises. If an `AGENTS.override.md` exists at the same level, Codex reads it instead.

## Project level

Use the repository's `AGENTS.md` ([template](../templates/agents.md)) as it is. Subfolders may have their own `AGENTS.md` for their codebase, next to their own `handbook.settings.json` ([SET-03](../../settings.md#set-03--use-the-nearest-settings-file-in-repositories-with-several-codebases)).

## Skills

Install the [handbook skills](../skills.md) in `.agents/skills/` in the repository for the team, or in `~/.agents/skills/` for every project. Codex reads a skill's name and description first and loads its full text only when it chooses the skill.

## Limits

| Setting | Codex |
| --- | --- |
| `autonomy: advise` | Read-only sandbox |
| `autonomy: implement` | Workspace-write sandbox; ask before network access and commands outside the workspace |
| `autonomy: deliver` | Also allow pushing feature branches; merge and deploy stay with people through branch protection |
| `approvalRequiredFor` | Approval policy that asks before untrusted commands, plus pipeline checks |

Reference: [Codex AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md).
