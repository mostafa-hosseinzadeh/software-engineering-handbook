# Collaboration and human interaction

How several agents share work, and where they stop for people. The handbook does not prescribe a number of agents or tool-specific features: those change with every tool and model release, several agents cost several times the tokens of one, and most coding work is hard to split without conflicts. It defines roles, topologies and handoffs instead, set in `agents` ([settings](../settings.md#agents)).

## AGT-06 — Give each agent one role with a defined scope

**Applies when:** assigning work to an agent · **Enforcement:** review · **Check:** each agent has one role; its changes stay within what the role and the task card allow.

| Role | Does | Task cards | May change |
| --- | --- | --- | --- |
| Implementer | Builds the change and its tests | [Feature](../work/feature.md), [bug fix](../work/bug-fix.md), [refactoring](../work/refactoring.md), [maintenance](../work/maintenance.md) | What the card allows |
| Reviewer | Reviews a change against the requirement, plan and rules | [Review checklist](../shared/change-workflow.md#review-checklist) | Nothing; writes labeled review notes ([REV-04](../shared/code-review.md#rev-04--label-every-review-comment)) |
| Tester | Adds tests or explores behavior | [Feature](../work/feature.md) (tests only), [manual QA](../lifecycle/quality-assurance.md) | Tests and test data only |
| Researcher | Answers questions and compares options | [Research](../work/research.md), [evaluation](../work/evaluation.md), [analysis](../work/analysis.md), [code comprehension](../work/code-comprehension.md) | Nothing |
| Documenter | Writes project and user documentation | [Business documentation](../work/business-documentation.md), [user documentation update](../work/user-documentation.md) | Documentation only |

An agent does not review its own change; a reviewer is a different agent with a fresh context, or a person.

## AGT-07 — Choose the simplest topology that pays off

**Applies when:** deciding how many agents work on a task · **Enforcement:** review · **Check:** the topology matches `agents.topology`; parallel agents never exceed `agents.maxParallel` and never edit the same files.

| Topology | How it works | Pays off when |
| --- | --- | --- |
| `single` (default) | One agent does the task and a person reviews | Most tasks |
| `author-reviewer` | A second agent with a fresh context reviews the change before a person does | Changes where a first review pass saves people time; cheap and effective |
| `lead-workers` | A lead splits the task into independent subtasks with non-overlapping files, assigns them to workers, and integrates and checks the results | Research across many sources, changes across several repositories, or many independent similar changes |

`agents.maxParallel` (default `3`) limits how many workers run at once in `lead-workers`. More agents cost more and conflict more; add them only when the subtasks are truly independent.

## AGT-08 — Hand work over through the same artifacts people use

**Applies when:** work passes between agents, or between an agent and a person · **Enforcement:** review · **Check:** every handoff is a requirement, plan, change, review notes or report that someone without the conversation can act on.

Agents hand work to each other through the same artifacts people use: the requirement, the plan ([GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually)), the change, the review notes and the handoff report ([AGT-11](#agt-11--end-every-task-with-the-standard-handoff-report)). Do not rely on what another agent "knows" from its own context; write it down. This keeps work resumable by anyone, human or agent, and reviewable afterwards.

## AGT-09 — Stop at the configured checkpoints

**Applies when:** an agent reaches a checkpoint in `agents.checkpoints` · **Enforcement:** review · **Check:** the agent stopped and got a person's answer at every configured checkpoint.

`agents.checkpoints` lists where an agent stops and waits for a person:

| Checkpoint | The agent stops |
| --- | --- |
| `unclear-requirement` (default) | When the requirement is missing, ambiguous or contradictory ([REQ-01](../lifecycle/requirements.md#req-01--start-every-task-from-a-written-requirement-in-proportion-to-its-size)) |
| `plan` (default) | After writing the plan of a large task, before implementing it |
| `before-commit` | Before each commit, to show the diff |
| `before-pull-request` | Before opening a pull request |
| `before-merge` (default) | Before merge; at every autonomy level, a person merges |

Concerns ([AGT-01](challenge-and-autonomy.md#agt-01--raise-concerns-before-implementing-in-one-short-block)) and approvals ([AGT-04](challenge-and-autonomy.md#agt-04--act-only-within-the-configured-autonomy)) are additional stops whenever they arise.

## AGT-10 — Between checkpoints, ask only when the answer changes the outcome

**Applies when:** an agent is unsure about something between checkpoints · **Enforcement:** review · **Check:** questions asked were ones whose answer changes the result; assumptions made instead are stated in the handoff.

Ask when the answer would change what is built, its scope, its risk or its cost, or when a rule says to ask ([GEN-06](../shared/working-principles.md#gen-06--ask-before-departing-from-a-must)). Otherwise make the most reasonable assumption, consistent with the code and the settings, state it, and continue. Batch questions instead of asking them one at a time. Missing evidence is uncertainty, not permission ([GEN-04](../shared/working-principles.md#gen-04--missing-evidence-is-uncertainty-not-permission)).

## AGT-11 — End every task with the standard handoff report

**Applies when:** an agent finishes or pauses a task · **Enforcement:** review · **Check:** the report has all five parts, and the usage part when `agents.accounting.record` is not `none`, and matches what was actually done.

```text
Done: [what changed, with commits or pull request]
Verified: [checks run and their actual results]
Not done: [what was left out, skipped or failed, and why]
Risks: [what could go wrong; assumptions made]
Decisions needed: [questions for the person, with a recommendation]
```

When `agents.accounting.record` is not `none`, the report ends with a **Usage** part ([AGT-15](models-and-usage.md#agt-15--record-token-and-model-usage-honestly-when-the-project-asks-for-it)).

The report extends the handoff in [FLOW-03](../shared/change-workflow.md#flow-03--handoff) and must be honest ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)). People stay accountable for what is merged ([TEAM-05](../lifecycle/team-practices.md#team-05--use-ai-tools-responsibly)).
