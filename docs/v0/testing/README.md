# Testing

**Status: planned.** This part will hold the testing strategy and rules shared by backend and frontend code:

- classifying tests by size (resources used) and scope rather than by ambiguous names;
- deterministic, isolated tests; test data; structure and naming; what each layer must test;
- a regression test for every bug fix ([bug-fix card](../work/bug-fix.md)); handling flaky tests; coverage as a signal, not a target;
- backend specifics such as contract and integration tests, and frontend specifics such as behavior-oriented component tests and accessibility checks.

Until then, database test rules are in [DATA-05](../backend/data-and-persistence.md#data-05--database-tests-two-independent-default-off-modes) and [DATA-06](../backend/data-and-persistence.md#data-06--maintain-a-complete-read-only-schema-test-script), and test conventions in [CODE-15](../shared/code-style.md#code-15--follow-the-local-test-conventions). See the [roadmap](../../ROADMAP.md).
