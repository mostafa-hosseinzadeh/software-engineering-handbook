# Intent and plan template

A plan for a large task ([GEN-11](../../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually), [FLOW-04](../../shared/change-workflow.md#flow-04--move-from-requirement-to-plan-to-change-to-review)). Put it in the pull request description or in the documentation repository, as `workflow.planLocation` says. The intent section can be written and agreed on its own first, before the steps are worked out.

```markdown
# Plan: [short title]

Requirement: [ID and link] · Task type: [type] · Status: draft | accepted | in progress | done
Owner: [person responsible] · Accepted by: [name, date]
Size: [S | M | L | XL] · Planned with: [model, effort] (when `agents.models` is set)

## Intent

- Goal: [what will be true when this is done, in one or two sentences]
- In scope: [what this plan changes]
- Out of scope: [what it deliberately does not change]
- Constraints: [contracts, data, performance, dates or settings that must hold]

## Steps

Each step is small, reviewable and leaves the system working. When `agents.models` is set, give each step its size and the model and effort it maps to ([AGT-13](../../agents/models-and-usage.md#agt-13--name-the-size-model-and-effort-of-each-step-in-plans)).

1. [Step] — size: [S | M | L | XL], [model, effort]; files or components: [...]; verified by: [tests or checks]
2. [Step] — ...

## Risks and rollback

- [Risk] — likelihood and impact; how it is reduced; how to roll back.

## Open questions

- [Question] — who answers it, by when.

## Progress

- [Date] Step 1 done in [commit or pull request]. [Deviations, findings and size changes with their reason.]
```
