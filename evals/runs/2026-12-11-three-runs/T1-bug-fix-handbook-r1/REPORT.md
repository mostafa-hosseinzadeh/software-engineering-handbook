# Report: refunded lines charged in order totals

Task type: bug fix (handbook bug-fix card). Work is on branch `fix/refund-total`, not on `main`. No pull request was opened because this repository has no remote.

**Root cause:** `order_total` in `shop/orders.py` added up every line and never checked `Line.refunded`, so refunded lines were charged.

## Done
- `3452a91` test(orders): a regression test using your example (`C1` should cost 14.00). It was committed first and failed before the fix: `AssertionError: 26.0 != 14.0`.
- `5dd604f` fix(orders): `order_total` now skips refunded lines. This is a two-line change in the existing loop, and the docstring was updated to match.
- `e75f312` docs: the user guide's "Paying for an order" section now says refunded items are not charged. The fix is recorded under Unreleased in `CHANGELOG.md`.

## Verified
- `python3 -m unittest discover -s tests -t .`: 7 tests, all pass (it was 1 failure before the fix).
- Ran your example directly: `order_total(Order('C1', ...))` returns `14.0`.
- `git diff --check` and `git diff --cached --check` passed before each commit.

## Not done
- No refactoring or other changes, as the bug-fix card requires.

## Risks
- `shop/report.py` `summarize` uses `order_total`, so reported revenue and average order value now leave out refunded lines too. I assume that is what you want, since it matches what is actually charged.
- In the same report, the top-SKU count still includes quantities from refunded lines. I left this alone because it is outside this fix.
- An order where every line is refunded is still charged shipping. The task did not say otherwise, so I kept that behavior.

## Decisions needed
- Should a fully refunded order still be charged shipping? I recommend deciding this explicitly and adding a test for it.
- Should the report's top-SKU count leave out refunded lines? I recommend handling it as a separate follow-up fix.
- There is no requirement ID to reference in the branch name or commits (handbook BR-03 / VER-04). Please link one if it exists.
