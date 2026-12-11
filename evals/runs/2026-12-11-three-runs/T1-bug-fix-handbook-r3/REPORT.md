# Report: refunded lines charged in order totals

Task type: bug fix (handbook bug-fix card). Work is on branch `fix/refund-total`, not merged (a person merges, per the `before-merge` checkpoint).

## Done

- `27a9af1` test(orders): regression test `test_refunded_line_is_not_charged` in `tests/test_orders.py`, using the order from the report (C1: tea 4.50 x 2, refunded cup 12.00, shipping 5.00 -> expected 14.00). Committed first; it failed with `AssertionError: 26.0 != 14.0`.
- `c773d54` fix(orders): `order_total` in `shop/orders.py` now skips lines with `refunded=True`. The user guide (`docs/user-guide.md`) now says refunded items are not charged, and `CHANGELOG.md` has an entry under Unreleased > Fixed.

**Root cause:** `order_total` added up every line and never checked the `Line.refunded` flag, so refunded lines were still charged.

## Verified

- Before the fix: `python3 -m unittest discover -s tests -t .` gave 7 tests run, FAILED (failures=1), the new test.
- After the fix: 7 tests run, OK. The existing test (26.00 with no refunds) passes unchanged, and no test was weakened.
- `git diff --check` and `git diff --cached --check` were clean before each commit.
- No linter is configured in the repository, so none was run.

## Not done (out of scope for a bug fix; suggested follow-ups)

- `shop/legacy_export.py` works out its own total (`shipping + sum(unit_price*quantity)`) and still includes refunded lines. That means the partner CSV export now shows a different total than the one we charge. I left it alone because the file is a partner integration whose output is kept as-is on purpose, and changing what it outputs would be a public API change that needs approval.
- `shop/report.summarize`: revenue now leaves out refunded lines, because it uses `order_total`. The top-SKU quantity count still includes refunded lines. I did not change this.

## Risks

- Daily report revenue drops for orders that have refunded lines. That is intended, but anyone comparing it with past reports should know about it.
- I assumed a refunded line is refunded in full (the flag is a boolean). Partial refunds are not modelled.

## Decisions needed

1. Should the legacy CSV export leave out refunded lines too? My recommendation is yes, so it matches what is charged, but only after the partner is told. That would be a separate change that needs approval.
2. Should the top-SKU count in the report leave out refunded quantities? My recommendation is yes, as a separate task.
3. There was no requirement ID for this bug, so the branch and commits do not reference one. Please add one if it exists.
