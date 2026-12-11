# Report: refunded lines charged in order totals

Task type: bug fix (handbook bug-fix card). Branch: `fix/refunded-line-totals`, not merged. The settings list `before-merge` as a checkpoint, so a person needs to review and merge it.

**Root cause:** `order_total` in `shop/orders.py` added up every line without checking `Line.refunded`, so refunded lines were still charged.

## Done

- `3001df9 test(orders): reproduce refunded line charged in order total`: adds `test_refunded_line_is_not_charged` to `tests/test_orders.py`, using the example from the bug report (expected 14.00). I committed it before the fix (TEST-09).
- `354a524 fix(orders): exclude refunded lines from totals`: `order_total` now skips refunded lines. Shipping is still charged. The same commit updates the docstring, `docs/user-guide.md` ("Refunded items are not charged.") and adds a "Fixed" entry under Unreleased in `CHANGELOG.md`.

## Verified

Command: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -t .`

- With only the test commit: 7 tests ran and 1 failed: `test_refunded_line_is_not_charged`, `AssertionError: 26.0 != 14.0`.
- With the fix: 7 tests ran, all passed.
- `git diff --check` and `git diff --cached --check` were clean before each commit.

## Not done

- **`shop/legacy_export.py`:** `export_csv` works out totals itself and still includes refunded lines. So the CSV sent to the partner still shows 26.00 for the example order. I left it alone because its header says it is "kept for a partner integration" and "deliberately left as it was", and changing it changes what the partner receives.
- **`shop/report.py`:** `summarize` gets revenue from `order_total`, so revenue now leaves out refunded lines. The top-SKU quantities still count refunded lines. I did not change that because the bug report doesn't cover it.
- **Tracked `__pycache__/*.pyc` files:** these are committed to the repository. I ran the tests with `PYTHONDONTWRITEBYTECODE=1` so they would not change. I suggest a separate cleanup task to remove them and add a `.gitignore`.

## Risks and assumptions

- **Shipping:** the expected 14.00 (9.00 + 5.00 shipping) shows shipping is still charged when a line is refunded. As a result, an order where every line is refunded still charges shipping. I kept that because it matches the example, but nothing in the report says it is intended.
- **Report revenue:** daily report revenue for orders with refunded lines will go down. That follows from the fix, but anyone who compares reports from before and after the change should know.

## Decisions needed

1. Should `legacy_export.export_csv` also leave out refunded lines? This depends on the partner contract, so someone has to check with the partner first. Recommendation: confirm with the partner, then fix it as its own task.
2. Should the report's top-SKU quantities leave out refunded lines? Recommendation: yes, as a follow-up.
3. Should an order with every line refunded still charge shipping? Recommendation: confirm with whoever owns the refund rules. The current code still charges it.
