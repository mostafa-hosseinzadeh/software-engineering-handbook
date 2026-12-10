# Review guide template

Copy the block below to the repository's review guide, for example `docs/review-guide.md`, and give it to human and agent reviewers alike. It condenses [REV-04](../../shared/code-review.md#rev-04--label-every-review-comment) and [REV-05](../../shared/code-review.md#rev-05--review-in-passes-from-scope-to-detail).

```markdown
# Review guide

## Passes

Review in this order. When a pass fails, report it and stop; later passes would be wasted.

1. Scope: the change does what its requirement or plan says, and nothing more.
2. Correctness and safety: behavior, edge cases, errors, security, data, contracts.
3. Design: fits the architecture and local conventions.
4. Tests: prove the behavior; none weakened.
5. Readability: names, structure, comments.

## Labels

Start every comment with one label, and cite the rule ID when one applies.

- blocking: a defect, a broken rule, a security or data risk, or a scope violation. Must be resolved before merge.
- suggestion: a better way that is not required. The author may decline with a reason.
- question: something the reviewer does not understand. Must be answered.
- nit: a small preference. May be ignored.

## Limits

- At most [3] nits per review. Choose the ones that matter.
- Do not ask for changes outside the task; open a separate task instead.
- An agent's review never replaces a human approval.

## This repository

- [Areas that need a specific reviewer, for example payments or database migrations.]
- [Repeated corrections that are not yet automated.]
```
