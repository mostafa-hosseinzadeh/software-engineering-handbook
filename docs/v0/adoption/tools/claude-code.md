# Claude Code

Claude Code reads `CLAUDE.md` files as memory at the start of every session, at user and project level, and supports skills and permission rules.

## User level: every project

Add the [user-level instructions](../user-level-setup.md#2-add-user-level-instructions-to-each-tool) to `~/.claude/CLAUDE.md`. They then apply to every project you open with Claude Code.

## Project level

Keep the instructions in `AGENTS.md` ([template](../templates/agents.md)), so other tools read the same file, and create a `CLAUDE.md` in the repository root that imports it:

```markdown
@AGENTS.md
```

Anything only Claude Code needs can follow the import line. Subfolders with their own `AGENTS.md` can have their own `CLAUDE.md` that imports it.

## Skills

Install the [handbook skills](../skills.md) in `.claude/skills/` in the repository to share them with the team, or in `~/.claude/skills/` to use them in every project. Each skill is a folder with its `SKILL.md`; Claude Code loads a skill's full text only when it is used.

## Limits

Map the `agents` settings to Claude Code's permission rules in `.claude/settings.json` ([AGT-05](../../agents/challenge-and-autonomy.md#agt-05--enforce-autonomy-with-permissions-branch-protection-and-gates)):

| Setting | Claude Code |
| --- | --- |
| `autonomy: advise` | Plan mode, or deny file edits |
| `autonomy: implement` | Allow edits and test commands; deny `git push` |
| `autonomy: deliver` | Also allow `git push` to feature branches and pull request commands; never merge or deploy commands |
| `approvalRequiredFor` | "Ask" rules for package installs, migrations, deletions and network commands |
| Gates | Hooks that run the formatter, linter and affected tests after edits ([GATE-02](../automated-gates.md#gate-02--run-checks-at-every-gate-from-fastest-to-strictest)) |

## With other models

Claude Code can be pointed at other providers that offer an Anthropic-compatible API, for example DeepSeek; see [models and providers](models-and-providers.md). The instruction files stay the same.

Reference: [Claude Code memory documentation](https://code.claude.com/docs/en/memory).
