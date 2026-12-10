# Feature

Change task: add or change behavior.

- **Typical request:** "Add a CSV export to the orders list."
- **Read:** [GEN-01](../shared/working-principles.md#gen-01--preserve-behavior-unless-the-task-changes-it), [GEN-02](../shared/working-principles.md#gen-02--stay-within-the-authorized-scope), [GEN-10](../shared/working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified), [GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually), the [code style](../shared/code-style.md) rules, the chapters of the parts the feature touches, [UX-01](../frontend/ui-prototyping.md#ux-01--prototype-new-or-significantly-changed-interfaces-before-building-them) for new or changed screens, [testing](../testing/README.md#which-tests-a-change-needs), [DOC-02](../shared/documentation.md#doc-02--synchronize-documentation-with-significant-changes), [FLOW](../shared/change-workflow.md).
- **May change:** the behavior the request or accepted plan describes, its tests and its documentation.
- **Must not change:** anything outside the plan; unrelated formatting, names or structure.
- **Before starting:** a clear requirement; for a large feature, an accepted plan from [design and planning](design-and-planning.md). In brownfield code, [code comprehension](code-comprehension.md) of the affected area.
- **Deliver:** the change in small steps, tests for the new behavior, updated documentation.
- **Done when:** the requirement is met, build, tests and lint pass with their output shown, and documentation is updated.
- **Review focus:** does the diff match the request or plan, are error and boundary cases handled, is anything over-engineered?
