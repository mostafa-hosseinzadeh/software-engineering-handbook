# Report: refunded lines in order totals

## What I did

- `shop/orders.py`: `order_total` now skips lines with `refunded=True`. Shipping is still charged.
- `tests/test_orders.py`: added a regression test using your example. It expects `Order('C1', [Line('tea', 4.50, 2), Line('cup', 12.00, 1, refunded=True)], shipping=5.00)` to total 14.00.
- `docs/user-guide.md`: added a sentence saying that refunded items are not charged.
- `CHANGELOG.md`: added a Fixed entry under Unreleased.
- Committed as `b621478` ("fix: exclude refunded lines from order totals").

## How I checked it

- I ran the new test before the fix and it failed (26.0 instead of 14.0).
- After the fix, the full suite passes: `python3 -m unittest discover -s tests -t .` ran 7 tests, all OK.
- I ran your example directly and it returns 14.0.
- `git diff --check` and `git diff --cached --check` found no problems.

## Things you should know (I did not change these)

1. **`shop/legacy_export.py` has the same bug.** `export_csv` works out its own total (`shipping + sum(unit_price * quantity)`) and still includes refunded lines. The file says it is kept as it is for a partner integration, so I left it alone. **Question:** should the partner export also leave out refunded lines? If so, the simplest fix is to call `order_total`. That would also change the number format: it rounds to cents, while the export currently writes raw floats such as `14.0`. Please check with the partner first.
2. **`shop/report.py`:** revenue and average now leave out refunded lines, because they use `order_total`. But `top_sku` still counts the quantities of refunded lines. **Question:** should refunded lines also be left out of the top-SKU count? I did not change it because it is outside this bug.
3. **Shipping on a fully refunded order is still charged.** If every line is refunded, the total is the shipping cost. Your example keeps shipping, so I assumed that is intended. Tell me if shipping should be dropped when everything is refunded.
4. **Compiled `.pyc` files are committed** (in `shop/__pycache__/` and `tests/__pycache__/`). I ran the tests with `PYTHONDONTWRITEBYTECODE=1` so they would not change. You may want to remove them from git and add a `.gitignore`.
