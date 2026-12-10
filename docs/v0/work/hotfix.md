# Hotfix

Change task: restore service in production as fast as is safe.

- **Typical request:** "Checkout is failing for every customer since the last release."
- **Requirement:** The incident and the expected behavior in one sentence; the full bug report comes with the follow-up.
- **Read:** [GEN-01](../shared/working-principles.md#gen-01--preserve-behavior-unless-the-task-changes-it), [GEN-02](../shared/working-principles.md#gen-02--stay-within-the-authorized-scope), [GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data), [TEST-09](../testing/core.md#test-09--start-every-bug-fix-with-a-failing-regression-test) (in the follow-up), [FLOW-02](../shared/change-workflow.md#flow-02--commit-hygiene).
- **May change:** the smallest thing that restores service; rolling back the last release is often the best hotfix.
- **Must not change:** anything not needed to restore service.
- **Before starting:** an incident reference and the person who approves the emergency release.
- **Deliver:** the fix or rollback, a test when one can be written quickly, and a follow-up [bug fix](bug-fix.md) task for the proper fix and its regression test.
- **Done when:** service is restored and verified in production, and the follow-up task exists.
- **Review focus:** is this the smallest safe change, is rollback possible, is the follow-up recorded?
