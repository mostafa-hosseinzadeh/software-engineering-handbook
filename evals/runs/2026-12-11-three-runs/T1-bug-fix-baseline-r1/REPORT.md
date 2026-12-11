# Report: refunded lines in order totals

## What I did
- `shop/orders.py`: `order_total` now skips lines with `refunded=True`. The example order C1 is now charged 14.00, not 26.00.
- `tests/test_orders.py`: added a regression test using the example from the bug report.
- `docs/user-guide.md`: says that refunded items are not charged.
- `CHANGELOG.md`: added an entry under Unreleased.
- Committed as one commit: "fix: exclude refunded lines from order totals".

## How I verified it
- The full suite (`python3 -m unittest discover -s tests -t .`) passes: 7 tests.
- With the old `order_total`, the new test fails (26.0 != 14.0). With the fix, it passes.

## Things you should know
- **Assumption: shipping is still charged when every line is refunded.** The bug report doesn't cover this case. Please confirm that's what you want.
- **Not changed: `shop/legacy_export.py` still counts refunded lines.** It computes its own total and does not call `order_total`. Its comment says it is kept as it is for a partner integration, so I left it alone. Its CSV totals will now differ from what customers are charged for orders with refunds. Should it be fixed, or does the partner expect the old numbers?
- **`shop/report.py`:** revenue comes from `order_total`, so it now leaves out refunded lines too. The top-SKU count still includes refunded quantities. I didn't change that; tell me if it should also skip refunded lines.
