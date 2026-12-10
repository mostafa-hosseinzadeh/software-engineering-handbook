# Kinds of work

The handbook applies differently depending on two things:

- **Project stage**, set once in the project's settings (`project.stage`, see [settings](../settings.md#project-stage)): `greenfield` or `brownfield`. It decides whose conventions win.
- **Task type**, stated for every task. It decides what to read, what may change, what to deliver and when the task is done.

Each task type has a one-page **card**. Read the card for your task and the rules it lists; you do not need the rest of the handbook for that task.

## Task types

**Change tasks** modify code, configuration or data:

| Task type | Use it to |
| --- | --- |
| [Feature](feature.md) | Add or change behavior |
| [Bug fix](bug-fix.md) | Correct behavior that does not match the requirement |
| [Hotfix](hotfix.md) | Restore service in production as fast as safely possible |
| [Incident response](incident-response.md) | Restore service and keep everyone informed when users are affected |
| [Refactoring](refactoring.md) | Improve structure without changing behavior |
| [Maintenance](maintenance.md) | Upgrade dependencies, configuration or tooling |
| [Modernization](modernization.md) | Replace or migrate a legacy area step by step |
| [Release](release.md) | Publish a new version of a part to its users |
| [User documentation update](user-documentation.md) | Write or update documentation for the people who use the system |

**Knowledge tasks** produce understanding, a decision or a plan, and change no code:

| Task type | Use it to |
| --- | --- |
| [Code comprehension](code-comprehension.md) | Understand how existing code works |
| [Business documentation](business-documentation.md) | Describe the business rules that existing code implements |
| [Research](research.md) | Answer a question from external sources, including best practices and heuristics |
| [Evaluation](evaluation.md) | Compare candidate solutions against criteria, with benchmarks where needed |
| [Analysis](analysis.md) | Examine a problem in an existing system: root cause, impact, performance or risk |
| [Requirements writing](requirements-writing.md) | Turn a need into an agreed, testable requirement file |
| [Post-incident review](post-incident-review.md) | Learn from an incident and plan what prevents the next one |
| [Estimation](estimation.md) | Estimate the size, effort or duration of work |
| [Design and planning](design-and-planning.md) | Turn a goal into a design and an ordered plan |
| [Prototype](prototype.md) | Test an idea with throwaway code |

Knowledge tasks are often the first phase of a change task: requirements writing before a feature, code comprehension before changing brownfield code, design and planning before a large feature ([GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually)). Run them as separate steps with their own output, so the change task starts from an agreed result.

## WORK-01 — Name the task type before starting

**Applies when:** starting any task · **Enforcement:** review · **Check:** the task type is stated in the request or plan.

State the task type in the task request or plan. If the request does not say, infer it and confirm with the requester when the inference matters (for example "fix" versus "refactor"). If a request mixes types, split it: do the parts as separate steps and commits, such as a refactoring commit followed by a feature commit, never one mixed change.

## WORK-02 — Stay within the card's scope

**Applies when:** doing any task · **Enforcement:** review · **Check:** the diff stays within the card's scope.

Change only what the card's **May change** line allows. Anything else you notice goes into the handoff as a suggested follow-up task. Reviewers check the diff against the card: a bug fix that also renames variables is out of scope.

## WORK-03 — Greenfield: establish conventions first

**Applies when:** the project stage is greenfield · **Enforcement:** review · **Check:** settings, agent instructions and tool checks exist before the first feature.

In a `greenfield` project the handbook's defaults are the project's conventions. Before the first feature, create the settings file and agent instructions, record the architecture decision, and set up formatting, linting, tests and CI checks so later work is checked by tools from the start.

## WORK-04 — Brownfield: understand before changing, record gaps

**Applies when:** the project stage is brownfield · **Enforcement:** review · **Check:** gaps against the handbook are recorded, not fixed in passing.

In a `brownfield` project the existing conventions win ([GEN-03](../shared/working-principles.md#gen-03--follow-the-local-dialect-first)). Understand the affected code before changing it, preserve behavior and contracts, and record differences from the handbook as migration items instead of fixing them in passing.

## WORK-05 — Knowledge tasks change nothing and show their evidence

**Applies when:** doing a knowledge task · **Enforcement:** review · **Check:** no source change; claims cite evidence.

A knowledge task does not modify source, configuration or data; any code it needs (benchmarks, prototypes) stays out of the main branch. Its output is a written artifact that:

- answers the question asked, first;
- separates verified facts (with their evidence: file and line, measurement, source link) from assumptions and opinions;
- states confidence and what was not checked;
- ends with recommended next tasks.

Store the artifact in the project's documentation location ([DOC-01](../shared/documentation.md#doc-01--keep-documentation-where-the-project-settings-say)) unless the requester only wants the answer.

## WORK-06 — Time-box open-ended work

**Applies when:** doing research, evaluation, analysis or a prototype · **Enforcement:** review · **Check:** a time box or stopping question was agreed.

Research, evaluation, analysis and prototypes agree a time box or a stopping question up front. When the box runs out, deliver what is known, what is still open and whether more time is worth it, instead of continuing silently.
