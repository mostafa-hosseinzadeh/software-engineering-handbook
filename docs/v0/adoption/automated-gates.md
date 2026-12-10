# Automated gates

Written instructions are advisory: people forget them and agents may not follow them every time. Rules that must always hold are enforced by tools at the points where a change passes.

## GATE-01 — Enforce must-hold rules with tools, not instructions

**Applies when:** a rule must hold for every change, or a review comment repeats ([REV-07](../shared/code-review.md#rev-07--turn-repeated-review-comments-into-rules)) · **Enforcement:** tool · **Check:** each must-hold rule maps to a check that fails the change, at the earliest gate that can run it.

Go through the rules marked `tool` in the [rule index](../rule-index.md) and the project's corrections list, and enforce each one with a check: formatter, linter rule, type check, test, dependency or secret scanner, schema or contract check, or a small custom script. Keep the mapping from rule ID to check in the repository, so a reviewer can see which rules are enforced and which still depend on review.

## GATE-02 — Run checks at every gate, from fastest to strictest

**Applies when:** setting up a repository's checks · **Enforcement:** tool · **Check:** the same checks run locally, in agent hooks where agents work, and in CI; CI is the gate that cannot be skipped.

| Gate | Runs | Typical checks |
| --- | --- | --- |
| Editor and pre-commit hook | On each save or commit, in seconds | Formatting, lint, secrets in the diff, file size |
| Agent hooks | When an agent edits files or finishes a task, in tools that support hooks | The same fast checks, plus the affected tests; blocking edits to protected paths |
| Continuous integration | On every push and pull request | Everything: build, all tests, coverage, dependency and security scans, contract and migration checks, generated files current |
| Branch protection | Before merge | Required CI checks green, required reviews, no self-approval ([REV-06](../shared/code-review.md#rev-06--never-approve-your-own-change)) |

Local hooks and agent hooks give fast feedback but can be bypassed; CI and branch protection cannot, so every must-hold check runs there too. Use one command per check, shared by all gates, so they do not drift apart.

## GATE-03 — Keep gates fast, reliable and explained

**Applies when:** a check is added or changed · **Enforcement:** review · **Check:** the check is deterministic, its failure message says what to fix and cites the rule ID, and the fast gates stay fast.

A gate that fails at random, or takes so long that people skip it, stops protecting anything. Fix or remove flaky checks ([TEST-11](../testing/core.md#test-11--treat-flaky-tests-as-defects)), move slow checks to CI, and write failure messages that say what is wrong, how to fix it, and which rule it enforces, so that both a person and an agent can act on them without asking.

## GATE-04 — Never bypass a gate silently

**Applies when:** a check blocks a change · **Enforcement:** review · **Check:** no change skips hooks or disables checks without a recorded reason and approval.

Do not skip hooks (for example with `--no-verify`), mark a failing check as optional, add suppression comments, or loosen thresholds to make a change pass. When a check is wrong, fix the check in its own change; when an exception is justified, record it next to the suppression with the reason and the approver. Agents must report a blocking check instead of working around it.
