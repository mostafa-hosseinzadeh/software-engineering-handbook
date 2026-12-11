# Using the handbook with AI tools

The handbook is tool-independent: every tool gets the same three things, in the way it understands.

1. **Instructions** that say "follow the handbook, read the settings, start with the compact rule index". In the repository this is [`AGENTS.md`](../templates/agents.md); at user level, the tool's user instruction file ([user-level setup](../user-level-setup.md)).
2. **Settings**: `handbook.settings.json`, read by the agent as a file.
3. **Optionally, skills** ([agent skills](../skills.md)) for tools that load them, and **limits** enforced by the tool's permissions ([AGT-05](../../agents/challenge-and-autonomy.md#agt-05--enforce-autonomy-with-permissions-branch-protection-and-gates)).

```mermaid
flowchart LR
    subgraph TOOLS["Agent tools"]
        CC["Claude Code"]
        CX["Codex"]
        GH["GitHub Copilot"]
        OT["Cursor, Gemini CLI, OpenCode,<br/>Cline, Aider and others"]
    end
    subgraph MODELS["Models behind them"]
        V["Vendor models"]
        DS["DeepSeek"]
        OR["OpenRouter: many models,<br/>including Meta Muse; BYOK"]
        OP["On-premises models"]
    end
    CC --> F1["CLAUDE.md imports AGENTS.md"]
    CX --> F2["AGENTS.md"]
    GH --> F3["AGENTS.md and<br/>.github/copilot-instructions.md"]
    OT --> F4["AGENTS.md, or the tool's rules file"]
    F1 & F2 & F3 & F4 --> HB["Handbook + handbook.settings.json"]
    V & DS & OR & OP -.-> TOOLS
```

The instruction file belongs to the **tool**, not to the model. Changing the model behind a tool (a vendor model, DeepSeek, a model through OpenRouter, or a model on your own servers) does not change where instructions live; it can change how well they are followed, so run an [evaluation](../evaluations.md) when you change models.

| Guide | Covers |
| --- | --- |
| [Claude Code](claude-code.md) | `CLAUDE.md` and `AGENTS.md`, user-level memory, skills, permissions |
| [Codex](codex.md) | `AGENTS.md` at user and repository level, skills, approvals and sandbox |
| [GitHub Copilot](copilot.md) | Repository, path-specific and personal instructions, `AGENTS.md`, coding agent |
| [Other tools](other-tools.md) | Cursor, Gemini CLI, OpenCode, Cline, Aider, Continue and tools without instruction files |
| [Models and providers](models-and-providers.md) | DeepSeek, OpenRouter (including Meta Muse models and bring-your-own-key), on-premises and air-gapped models, choosing a model |

Tool features change often. The guides name the files and settings documented by each tool at the time of writing; check the tool's current documentation when something does not load.
