# Model choice and usage accounting

Which model and effort an agent uses for each task and plan step, and how token and model usage is recorded. Model names and effort levels change with every tool and model release, so the handbook sizes the work and the project's settings map each size to a model and effort, in `agents.models` and `agents.accounting` ([settings](../settings.md#agents)). These rules apply when people or agents can choose between several models or effort levels; with only one, use it and skip AGT-12 to AGT-14.

Correctness comes first ([order of precedence](../README.md#order-of-precedence)). Use the cheapest model and effort that does the work well, not the cheapest one available, and never judge people or agents by how few tokens they used.

## AGT-12 — Size agent work by difficulty and risk, and use the matching model and effort

**Applies when:** starting a task or a plan step, and `agents.models` maps sizes to models · **Enforcement:** review · **Check:** the task or step has a size; the model and effort used match the size's mapping, or the difference is explained.

Size the work with the t-shirt sizes of [PLAN-02](../lifecycle/planning-and-estimation.md#plan-02--estimate-with-ranges-in-the-projects-unit) (S, M, L, XL), whatever `planning.estimationUnit` the project uses for people. The size says how hard the work is to get right, not how much text changes:

| Size | The work | Examples |
| --- | --- | --- |
| S | Mechanical or fully specified; the right result is obvious and easy to check | A rename across files, a formatting fix, a test following an existing pattern, a typo |
| M | Ordinary work in known code, with a clear requirement | A small feature or bug fix following existing patterns |
| L | Several components, an unclear cause, or choices between designs | A bug without a known cause, a feature across layers, a refactoring with a safety net to build |
| XL | Novel, ambiguous or high-risk work, where a mistake is costly or hard to see | Concurrency, security, data migrations, planning a large task |

- **Floors.** Work that touches anything in `agents.approvalRequiredFor` (a schema change, a public API, security-sensitive code) is at least M, however small the diff.
- **Planning.** Plan a task at a size at least as high as its hardest step ([AGT-13](#agt-13--name-the-size-model-and-effort-of-each-step-in-plans)).
- **Review.** Review a change at a size no lower than the one it was written at; a reviewer with a weaker model misses what the author got wrong.

`agents.models` maps each size to a model and an effort level, as the agent tool names them. List only models approved for the project's code and data ([TEAM-05](../lifecycle/team-practices.md#team-05--use-ai-tools-responsibly), [models and providers](../adoption/models-and-providers.md)). A size with no mapping uses the next mapped size up.

An agent changes its own model or effort only where the tool allows it, for example when starting a subagent, and only within `agents.autonomy` ([AGT-04](challenge-and-autonomy.md#agt-04--act-only-within-the-configured-autonomy)). Otherwise it tells the person which model and effort the next task or step needs. Change models between steps, not in the middle of one: a new model starts without the conversation, so hand over through the plan ([AGT-08](collaboration.md#agt-08--hand-work-over-through-the-same-artifacts-people-use)).

## AGT-13 — Name the size, model and effort of each step in plans

**Applies when:** writing a plan ([GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually)) and `agents.models` maps sizes to models · **Enforcement:** review · **Check:** the plan states the size, model and effort it was written with, and each step has a size with its model and effort.

A plan is where the cost of the work is decided. Write it with a strong model, then let each step run at its own size: a large task often has one XL step and several S or M steps. Record the sizes in the plan ([plan template](../adoption/templates/plan.md)), so that whoever picks up a step, person or agent, starts it with the right model. When the plan changes, re-size the steps that changed.

## AGT-14 — Move up one size after repeated failure, instead of retrying

**Applies when:** a step fails twice at its size: its checks still fail, or review rejects it for the same reason · **Enforcement:** review · **Check:** no step was attempted more than twice at one size; every change of size is recorded with its reason.

Do not keep retrying with the same model and effort: it spends tokens without new information. After the second failure, move the step up one size, record the change and why in the plan's progress and in the usage record, and try again. When the step fails at XL, or the agent cannot change the model itself, stop and report to the person with what was tried ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)). A step that turns out to be easier than planned may move down a size; record that too.

## AGT-15 — Record token and model usage honestly when the project asks for it

**Applies when:** an agent finishes or pauses a task, or opens a pull request, and `agents.accounting.record` is not `none` · **Enforcement:** review · **Check:** the usage record is in the configured place, for the configured unit, has every field, and says where each number came from; with `agents.accounting.pullRequest`, every pull request an agent opened has a **Usage** section in its description.

`agents.accounting.record` sets where usage is recorded:

| Value | Where |
| --- | --- |
| `none` (default) | Nowhere |
| `handoff` | A **Usage** part at the end of the handoff report ([AGT-11](collaboration.md#agt-11--end-every-task-with-the-standard-handoff-report)) |
| `repository` | The handoff report, and one file per task (or per pull request, see below) in `agents.accounting.path` inside `documentation.path` in the documentation repository, named `YYYY-MM-DD-<short-title>.md` |
| `tracker` | The handoff report, and a comment on the task's item in the issue tracker |

`agents.accounting.unit` sets what one record covers: `task` (default), or `pull-request`, where each pull request gets its own record of the work on its branch, so a task delivered in several pull requests has several records. With `agents.accounting.pullRequest` set to `true`, the record also goes into the pull request's description, in a **Usage** section, so reviewers see what the change cost next to the change.

```text
Usage:
  Task: [requirement ID or title] · Pull request: [number, when the unit is pull-request] · Type: [task card] · Size: [planned] → [actual]
  Planned with: [model, effort]
  Steps: [step or role: size, model, effort; one per line]
  Size changes: [step: from → to, and why; or none]
  Tokens: input [n] · output [n] · cached [n] · Source: [tool | provider-billing | estimated | unavailable]
  Cost: [amount and currency, or unknown] · Duration: [wall-clock time]
  Rework: [failed attempts and review rounds] · Outcome: [merged | changed | rejected | open]
```

- **Honest numbers.** Copy the numbers the agent tool or the provider reports. Many tools do not show an agent its own usage: then write `unavailable`, or give an estimate marked `estimated`, never an estimate presented as a measurement ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)). When several agents worked on the task, add up their usage and list each in **Steps**.
- **Nothing sensitive.** A usage record holds only these fields: no prompts, code, tool output, secrets or personal data ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)).
- **One file per record.** In `repository`, each task, or each pull request when the unit is `pull-request`, gets its own file, so records never conflict between branches. Commit it with the task's last change, or with the handoff when the task is paused; for a pull request, commit it on the pull request's branch just before opening it.
- **Keep it current.** Work done after a pull request is opened, such as review rounds, is added to the same record and to the description before the pull request merges. Numbers measured at a point in time say so, for example `Tokens: … (up to opening the pull request)`.
- **Measure from the tool's own records.** When the agent tool keeps session logs with per-response usage, sum them with a small script that counts each response once, and give `tool` as the source; include the usage of any subagents.

Kept records show which sizes and models work for which kinds of task; use them to adjust the mapping in `agents.models`.
