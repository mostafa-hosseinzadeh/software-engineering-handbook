# Adoption kit

What a project needs to start using the handbook, for people and agents alike, and to keep it working: templates to copy, rules for turning must-hold rules into automated gates, and evaluations that check instructions still work.

## Getting started

To follow the handbook in every project you open, start with the [user-level setup](user-level-setup.md). For tool-specific steps, see [using the handbook with AI tools](tools/README.md): [Claude Code](tools/claude-code.md), [Codex](tools/codex.md), [GitHub Copilot](tools/copilot.md), [other tools](tools/other-tools.md), and [models and providers](tools/models-and-providers.md) such as DeepSeek, OpenRouter and on-premises models.

1. Copy the [example settings](../handbook.settings.example.json) to `handbook.settings.json` in the root of each repository and adjust it ([settings](../settings.md)).
2. Add an `AGENTS.md` from the [template](templates/agents.md), with the repository's build and test commands.
3. Add the [pull request template](templates/pull-request.md) and the [review guide](templates/review-guide.md).
4. Enforce the must-hold rules with [automated gates](automated-gates.md).
5. Install the handbook's [agent skills](skills.md) in agent tools that support skills.
6. Give agents requests in the shape of the [task request templates](templates/task-requests.md).
7. Build a small [evaluation](evaluations.md) set and run it whenever the instructions change.

## Pages

| Page | Rules | Covers |
| --- | --- | --- |
| [Automated gates](automated-gates.md) | GATE-01 to GATE-04 | Enforcing must-hold rules with tools, checks at every gate, fast and explained checks, no silent bypass |
| [Evaluations](evaluations.md) | EVAL-01 to EVAL-03 | A set of real tasks, running it when instructions change, keeping it free of private data |

## Templates

| Template | Use it for |
| --- | --- |
| [AGENTS.md](templates/agents.md) | Pointing people and agents to the settings and the rule index, with a corrections section |
| [Pull request](templates/pull-request.md) | Describing a change with its requirement, verification, risks and checklist |
| [Review guide](templates/review-guide.md) | Review passes, comment labels and the nit limit |
| [Intent and plan](templates/plan.md) | Planning a large task |
| [Agent skills](skills.md) | The task cards as installable agent skills, generated from the handbook |
| [Task requests](templates/task-requests.md) | Asking for a feature, bug fix, refactoring or investigation |
| [Requirement](../lifecycle/templates/requirement.md) | Writing a requirement |
| [Decision record](../architecture/templates/decision-record.md) | Recording an architecture decision |
| [Architecture document](../architecture/templates/architecture-document.md) | Describing a system's architecture |
