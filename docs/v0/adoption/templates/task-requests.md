# Task request templates

Short requests that give an agent, or a colleague, everything it needs up front: the task type, the scope, the constraints and when it is done. Requests that leave these out lead to guessing, and guessing leads to changes nobody asked for ([REV-01](../../shared/code-review.md#rev-01--change-only-what-the-task-needs)).

## Feature

```text
Task: feature. Follow the handbook and handbook.settings.json.
Requirement: [ID or link; acceptance criteria to cover].
Scope: [components or files that may change]. Do not change: [what must stay as it is].
Constraints: [contracts, performance, compatibility, settings].
Plan: [write a plan first and wait for my acceptance | no plan needed].
Done when: every listed acceptance criterion has a passing test, checks pass, documentation is updated, and you report what you verified.
```

## Bug fix

```text
Task: bug fix. Follow the handbook and handbook.settings.json.
Problem: [observed behavior] instead of [expected behavior, with requirement ID if any].
Reproduce: [steps, input, environment, logs].
Scope: the code that causes the defect and its tests only.
Done when: a test reproduces the bug and fails before the fix, passes after it, other tests still pass, and you report the root cause.
```

## Refactoring

```text
Task: refactoring. Follow the handbook and handbook.settings.json.
Goal: [the structural improvement and why it is needed].
Scope: [files or modules]. Behavior, public contracts and tests' expectations must not change.
Done when: the same tests pass before and after without changes to their assertions, and the diff contains only the refactoring.
```

## Investigation

```text
Task: analysis. Follow the handbook and handbook.settings.json. Change nothing.
Question: [what we need to know, for example the root cause of an error or the impact of a change].
Where to look: [code areas, logs, dashboards, time range].
Time box: [duration].
Deliver: findings with evidence (file and line references, queries, measurements), the confidence of each, and the options with a recommendation.
```
