# Pull request template

Copy the block below to `.github/pull_request_template.md`, or the equivalent for your hosting platform. It follows [REV-03](../../shared/code-review.md#rev-03--keep-changes-small-and-describe-them-for-the-reviewer) and the [review checklist](../../shared/change-workflow.md#review-checklist).

```markdown
## Requirement

[Requirement ID and link, for example R-0042. Acceptance criteria covered: R-0042.AC-1, AC-2.]

## Task type

[Feature, bug fix, refactoring, maintenance, … — see the handbook's kinds of work.]

## What and why

[What changed and why, in a few sentences. Link the accepted plan when one is required.]

## Verification

[The checks you ran and their actual results: tests, lint, build, manual checks.]

## Left out and risks

[What is deliberately not in this change, what could go wrong, and how to roll it back.]

## Checklist

- [ ] Implements the requirement and nothing more; no unrelated formatting or refactoring.
- [ ] Behavior and public contracts preserved except for the intended change.
- [ ] Tests prove the change; no test was weakened.
- [ ] No secrets or sensitive data in code, logs or tests.
- [ ] Project and user documentation updated in every configured language, or not needed.
- [ ] Changelog updated.
- [ ] Small, meaningful commits that cite the requirement.
```
