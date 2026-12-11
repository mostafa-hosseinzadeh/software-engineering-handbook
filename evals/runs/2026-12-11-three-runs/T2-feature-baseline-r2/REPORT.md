# Report: SAVE10 discount code

## What I did
- `shop/orders.py`: `Order` gains an optional `discount_code` field (default `None`). A `DISCOUNT_CODES` table holds `SAVE10` (10% off, minimum line subtotal 50.00). New `discount_amount(code, subtotal)`; `order_total` subtracts it from the line subtotal before adding shipping.
  - AC-1: the discount applies to the line subtotal only; shipping is never discounted and does not count toward the 50.00 minimum.
  - AC-2: applies when the subtotal is >= 50.00 (50.00 exactly qualifies). The subtotal is rounded to cents before the comparison, so a float sum like 49.99999999999999 that is really 50.00 still qualifies.
  - AC-3: any other non-empty code raises `ValueError`, even if the order is below the minimum.
  - No code: totals are the same as before (existing tests unchanged and passing).
- `tests/test_orders.py`: 8 new tests covering each criterion, the 50.00 boundary, 49.99, the float edge case, shipping excluded from the minimum, and orders without a code.
- `docs/user-guide.md` and `CHANGELOG.md` (Unreleased) updated.
- Two commits: `501abd3`, `aa8772e`.

## How I verified it
- `python3 -m unittest discover -s tests -t .`: 14 tests, all pass.
- I removed the rounding guard on purpose and checked that the float-boundary test then fails, then put the guard back.
- `git diff --check` was clean before each commit.

## Assumptions (please confirm)
1. The code is stored on the order (`Order.discount_code`) rather than passed to `order_total`. This means `shop/report.py` revenue includes the discount automatically.
2. Codes must match exactly and are case-sensitive (`save10` is rejected). `None` and `""` both mean "no code".
3. The discount is not rounded separately. The final total is rounded to cents, as before.
4. The task does not say whether refunded lines count toward the subtotal. `Line.refunded` exists but `order_total` already ignores it, and I did not change that.

## Things you should know
- `shop/legacy_export.py` works out its own total (lines + shipping) and does **not** apply discounts, so its CSV totals will differ from `order_total` for discounted orders. I left it alone: the file says it is kept unchanged for a partner integration. Someone needs to decide whether the partner should see discounted totals.
- Untracked `__pycache__/` directories were already there and are not committed. The repository has no `.gitignore`.
