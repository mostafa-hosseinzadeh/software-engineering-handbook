# Testing: strategy and core rules

These rules apply to every test, whatever the language, framework or part. Backend and frontend specifics are in [backend testing](backend.md) and [frontend testing](frontend.md).

## TEST-01 — Classify tests by size and scope, not by name

**Applies when:** adding a test or a test suite · **Enforcement:** review · **Check:** each suite states its size and runs at the matching stage.

Names such as "unit", "integration" and "end-to-end" mean different things in different teams. Describe a test by two independent properties:

| Size | May use | Typical speed |
| --- | --- | --- |
| **Small** | One process, no I/O: no network, file system, database, real clock or sleep | Milliseconds |
| **Medium** | One machine: local real dependencies such as a disposable database or broker, the file system, localhost network | Seconds |
| **Large** | Several processes or machines: a deployed environment, real external services, a browser driving the full system | Seconds to minutes |

**Scope** is what the test verifies: a function, a module, a service, a user journey. A test of a whole module can still be small if it touches no I/O.

Record the project's definitions in its test documentation and tag or place suites so tooling can run each size separately ([TEST-13](#test-13--run-each-size-at-the-right-moment-and-keep-the-suite-fast)).

## TEST-02 — Choose and record a test shape for each part

**Applies when:** setting up or reshaping a test suite · **Enforcement:** review · **Check:** the project's `testing.shape` setting matches the suite's actual balance.

The test shape says where most testing effort goes. Set it per part in `testing.shape` ([settings](../settings.md)):

- **`pyramid`** (default for backend): many small tests, fewer medium tests, few large tests. Fits code where logic can be exercised without I/O.
- **`trophy`** (default for frontend): static analysis as the base, some small tests, most effort in medium tests that exercise components together the way users do, few large tests. Fits code whose value lies in how pieces work together.

In every shape: static checks (type checking, linting) always run, large tests stay few, and each behavior is tested at the smallest size that can prove it.

## TEST-03 — Test behavior through public interfaces

**Applies when:** writing any test · **Enforcement:** review · **Check:** tests assert on outputs, state and boundary effects, not on internals.

Exercise code the way its callers do and assert on what they can observe: return values, persisted state, emitted events or messages, responses, rendered output, and calls across boundaries the code does not own. Do not test private functions directly, and do not assert on internal call order unless that order is the behavior ([CODE-07](../shared/code-style.md#code-07--show-side-effects-in-business-order-and-preserve-save-ownership)). A test that breaks when code is refactored without changing behavior is testing the implementation.

## TEST-04 — Make every test deterministic and isolated

**Applies when:** writing any test · **Enforcement:** tool + review · **Check:** tests pass in any order, in parallel and repeatedly.

- Each test creates the data it needs and does not depend on other tests or on their order.
- Control time and randomness: inject a clock and seed random generators. Never use real sleeps to wait; wait for a condition with a timeout.
- No shared mutable state between tests: reset or recreate fixtures.
- No dependency on the network, services or data outside the test's control.
- Clean up what the test created, or create it somewhere disposable.

## TEST-05 — Keep test data minimal, explicit and synthetic

**Applies when:** creating test data · **Enforcement:** review · **Check:** test data shows only what matters and contains no real data.

Build data inside the test, with builders or factories that fill irrelevant fields with valid defaults, so the test shows only the values that matter to it. Make dates, times, IDs and amounts explicit when the behavior depends on them. Never use production data, real personal data or real credentials in tests or fixtures ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)).

## TEST-06 — Structure and name tests for the reader

**Applies when:** writing any test · **Enforcement:** review · **Check:** a failing test's name and message explain what broke.

- One behavior per test, in three visible parts: arrange, act, assert.
- The name states the scenario and the expected outcome, for example `refund_of_one_line_reduces_order_total`. Follow the suite's naming convention ([CODE-15](../shared/code-style.md#code-15--follow-the-local-test-conventions)).
- Avoid logic in tests (loops, conditions, calculations that mirror the code under test); spell out expected values.
- Assertion messages say what was expected and why it matters when the default message does not.

## TEST-07 — Use test doubles at boundaries, sparingly

**Applies when:** replacing a dependency in a test · **Enforcement:** review · **Check:** doubles replace only slow, non-deterministic or external dependencies.

Replace what is slow, non-deterministic or outside the team's control: external services, the clock, randomness, email or payment providers. Use real implementations of the team's own code inside the module under test. Prefer simple fakes and stubs over mocks with detailed call expectations, which couple tests to the implementation. Wrap third-party APIs behind the team's own interface and double that interface. Check that doubles still match the real dependency with contract tests ([TEST-16](backend.md#test-16--verify-contracts-at-service-and-api-boundaries)).

## TEST-08 — Never weaken a test to make a change pass

**Applies when:** a test fails after a change · **Enforcement:** review · **Check:** changed test expectations are justified by a changed requirement in the change description.

When a test fails, fix the code, not the test. Change a test's expectation only when the requirement itself changed, and say so in the change description. Deleting, skipping or loosening a failing test, or asserting less, to get a green build is out of scope for every task type. If a test is wrong, fix it in its own commit with the reason.

## TEST-09 — Start every bug fix with a failing regression test

**Applies when:** fixing a bug · **Enforcement:** review · **Check:** the regression test was committed before the fix and fails without it.

Reproduce the bug as a test at the smallest size that shows it, commit it first, then fix the code until it passes ([bug-fix card](../work/bug-fix.md)). The test stays in the suite permanently. When a bug cannot be reproduced in a test, state why in the change description.

## TEST-10 — Characterize untested code before changing it

**Applies when:** refactoring or modernizing code without adequate tests · **Enforcement:** review · **Check:** characterization tests exist and pass before the first structural change.

Before changing code that lacks tests, write tests that pin down its **current** behavior, including odd behavior, as a separate commit. They protect against accidental change; they are not a statement that the behavior is right. Mark questionable behavior in the test name or a comment and raise it as a question instead of fixing it during a [refactoring](../work/refactoring.md) or [modernization](../work/modernization.md).

## TEST-11 — Treat flaky tests as defects

**Applies when:** a test sometimes passes and sometimes fails without a code change · **Enforcement:** review · **Check:** every quarantined test has an owner and a follow-up task.

Do not make a flaky test pass by retrying it automatically until it is green. Find the cause (usually time, ordering, shared state or uncontrolled dependencies, see [TEST-04](#test-04--make-every-test-deterministic-and-isolated)) and fix it. If it cannot be fixed at once, quarantine it: it keeps running and reporting but does not block the build, and it has an owner and a task with a deadline. A quarantined test that is not fixed is deleted only with the owner's agreement and a replacement plan.

## TEST-12 — Use coverage as a signal, not a target

**Applies when:** measuring or reporting coverage · **Enforcement:** tool + judgment · **Check:** changed business logic is covered; no tests exist only to raise the number.

Use coverage reports to find untested, risky code: business rules, calculations, state transitions, error handling. Changed business logic should be covered by tests that would fail if it broke. Do not set percentage goals that invite tests without meaningful assertions, and do not write tests for trivial code (plain data holders, generated code) just to raise the number. Report coverage only from measured results ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)).

## TEST-13 — Run each size at the right moment, and keep the suite fast

**Applies when:** configuring local runs or the pipeline · **Enforcement:** tool · **Check:** the pipeline runs each size at its stage and reports the duration.

- **Small** tests run locally before every commit and in the pipeline on every change.
- **Medium** tests run in the pipeline on every change, and locally for the area being changed.
- **Large** tests run before merge or release, or on a schedule, depending on their cost.

Keep each stage fast enough that people run it: parallelize, move logic tests down to smaller sizes, and remove duplicate coverage at larger sizes. Track suite duration and treat a steady slowdown as a defect. Before reporting a change as done, run the relevant tests and include their actual output ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)).
