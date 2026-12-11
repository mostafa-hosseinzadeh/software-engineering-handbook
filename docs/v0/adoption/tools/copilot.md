# GitHub Copilot

Copilot reads several kinds of instructions; which ones depends on where it runs (the editor, the command line, GitHub.com or the coding agent).

## Project level

| File | Use it for |
| --- | --- |
| `AGENTS.md` | The handbook instructions ([template](../templates/agents.md)), shared with other tools. The Copilot coding agent and the editors read it. |
| `.github/copilot-instructions.md` | Repository-wide instructions that Copilot always reads. Keep it to one line that points to `AGENTS.md`, or repeat the "Start here" section, so all Copilot surfaces see it. |
| `.github/instructions/*.instructions.md` | Path-specific instructions, for example for a frontend folder with its own settings. |

A minimal `.github/copilot-instructions.md`:

```markdown
Follow AGENTS.md in the repository root: it applies the Software Engineering Handbook with the settings in handbook.settings.json.
```

When instructions conflict, Copilot may not choose consistently, so keep the handbook instructions in one place and let the other files point to it.

## User level: every project

| Where Copilot runs | Personal instructions |
| --- | --- |
| Command line | `$HOME/.copilot/copilot-instructions.md` |
| GitHub.com chat | Personal instructions in your Copilot settings on GitHub.com |
| Editors | The editor's user-level instructions setting or file (see your editor's Copilot documentation) |

Put the [user-level instructions](../user-level-setup.md#2-add-user-level-instructions-to-each-tool) there. Organization administrators can also set organization instructions, which suit a team-wide pointer to the handbook.

## Limits

Copilot's coding agent works on its own branch and opens pull requests; branch protection with required human reviews keeps merging with people ([AGT-05](../../agents/challenge-and-autonomy.md#agt-05--enforce-autonomy-with-permissions-branch-protection-and-gates)). Required status checks enforce the gates ([GATE-02](../automated-gates.md#gate-02--run-checks-at-every-gate-from-fastest-to-strictest)).

Reference: [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions).
