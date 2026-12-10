# Bug fix

Change task: correct behavior that does not match the requirement.

- **Typical request:** "Totals are wrong when an order has a refunded line."
- **Requirement:** A bug report: expected and actual behavior, steps to reproduce, and the requirement it breaks, if one exists ([REQ-01](../lifecycle/requirements.md#req-01--start-every-task-from-a-written-requirement-in-proportion-to-its-size)).
- **Read:** [GEN-01](../shared/working-principles.md#gen-01--preserve-behavior-unless-the-task-changes-it), [GEN-02](../shared/working-principles.md#gen-02--stay-within-the-authorized-scope), [CODE-11](../shared/code-style.md#code-11--handle-exceptions-at-the-boundary-already-responsible-for-them), the rules of the area the bug is in, [TEST-08](../testing/core.md#test-08--never-weaken-a-test-to-make-a-change-pass), [TEST-09](../testing/core.md#test-09--start-every-bug-fix-with-a-failing-regression-test), [REV-01](../shared/code-review.md#rev-01--change-only-what-the-task-needs), [FLOW](../shared/change-workflow.md).
- **May change:** the code that causes the defect, and tests.
- **Must not change:** anything else. No refactoring, renaming, reformatting or "while I'm here" improvements; propose them as follow-up tasks.
- **Before starting:** reproduce the bug. Write a test that fails because of it and commit that test first.
- **Deliver:** the smallest change that makes the failing test pass without weakening the test, plus the root cause in one or two sentences.
- **Done when:** the new test passes, all other tests still pass, and the change description names the root cause.
- **Review focus:** is the fix at the root cause rather than the symptom, is the diff minimal, was the test changed to pass?
