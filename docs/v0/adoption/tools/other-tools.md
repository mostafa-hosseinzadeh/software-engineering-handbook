# Other tools

Most current agent tools read `AGENTS.md`; the rest can be told to. The pattern is always the same: the tool's instruction file points to the handbook and the settings.

| Tool | Project level | User level |
| --- | --- | --- |
| Cursor | Reads `AGENTS.md` in the root and subfolders; `.cursor/rules` for scoped rules | User rules in Cursor's settings |
| Gemini CLI | Reads `GEMINI.md` by default; add `AGENTS.md` with `"context": { "fileName": ["AGENTS.md", "GEMINI.md"] }` in `.gemini/settings.json` | The same setting and a `GEMINI.md` in `~/.gemini/` |
| OpenCode | Reads `AGENTS.md` | Its global configuration folder; see its documentation |
| Cline, Roo Code, Kilo Code | Rules files in the repository; point them to `AGENTS.md` | Global rules in the extension's settings |
| Aider | Load the file with `--read AGENTS.md`, or `read: [AGENTS.md]` in `.aider.conf.yml` | `~/.aider.conf.yml` with the user-level instructions file in `read` |
| Continue | Rules in `.continue/rules/`; add one that points to `AGENTS.md` | Rules in the user configuration |
| OpenHands | Repository instructions as its documentation describes; point them to `AGENTS.md` | Its user settings |

## Tools without instruction files

When a tool reads no instruction file, such as a plain chat window, start each task with a request from the [task request templates](../templates/task-requests.md) and paste or attach:

1. The project's `handbook.settings.json`.
2. The [compact rule index](../../rule-index-compact.md).
3. The task's card from [kinds of work](../../work/README.md), and the rules it lists.

This costs a few thousand tokens per task and gives the same instructions as any other tool.

## Checking a tool

After setting up a tool, ask it: "Which handbook settings apply here, and which task card would you use to fix a failing test?" A correct answer names the settings files in order and the bug fix card. Then run the project's [evaluation](../evaluations.md).

Tool features change often; check each tool's documentation when a file is not picked up.
