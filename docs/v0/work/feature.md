# Feature

Change task: add or change behavior.

- **Typical request:** "Add a CSV export to the orders list."
- **Requirement:** A requirement file with acceptance criteria, agreed by its owner ([REQ-01](../lifecycle/requirements.md#req-01--start-every-task-from-a-written-requirement-in-proportion-to-its-size)).
- **Read:** [GEN-01](../shared/working-principles.md#gen-01--preserve-behavior-unless-the-task-changes-it), [GEN-02](../shared/working-principles.md#gen-02--stay-within-the-authorized-scope), [GEN-10](../shared/working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified), [GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually), the [code style](../shared/code-style.md) rules, the chapters of the parts the feature touches, [UX-01](../frontend/ui-prototyping.md#ux-01--prototype-new-or-significantly-changed-interfaces-before-building-them) for new or changed screens, [testing](../testing/README.md#which-tests-a-change-needs), [DOC-02](../shared/documentation.md#doc-02--synchronize-documentation-with-significant-changes), [UDOC-01](../shared/user-documentation.md#udoc-01--update-user-documentation-with-every-user-visible-change), [REV-01](../shared/code-review.md#rev-01--change-only-what-the-task-needs), [FLOW](../shared/change-workflow.md).
- **May change:** the behavior the request or accepted plan describes, its tests and its documentation.
- **Must not change:** anything outside the plan; unrelated formatting, names or structure.
- **Before starting:** an agreed requirement ([REQ-07](../lifecycle/requirements.md#req-07--validate-requirements-before-building)); for a large feature, an accepted plan from [design and planning](design-and-planning.md). In brownfield code, [code comprehension](code-comprehension.md) of the affected area.
- **Deliver:** the change in small steps, tests for the new behavior, updated documentation.
- **Done when:** every acceptance criterion has a passing test or a recorded manual check ([REQ-09](../lifecycle/requirements.md#req-09--trace-requirements-to-plans-code-tests-and-releases)), build, tests and lint pass with their output shown, and documentation is updated.
- **Review focus:** does the diff match the requirement and plan, and nothing more, are error and boundary cases handled, is anything over-engineered?
