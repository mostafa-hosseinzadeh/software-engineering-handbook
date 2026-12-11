# Report: SAVE10 discount code

## What I did
- `shop/orders.py`: added an optional `discount_code` field to `Order` (default `None`), a `DISCOUNT_CODES` table, and `discount_amount(code, subtotal)`. `order_total` now subtracts the discount from the line subtotal before adding shipping.
  - AC-1: SAVE10 takes 10% off the line subtotal; shipping is never discounted.
  - AC-2: applies only when the line subtotal is >= 50.00 (inclusive; shipping does not count towards the minimum). Otherwise the total is unchanged.
  - AC-3: any code other than a known one raises `ValueError`, even when the order is below the minimum.
  - No code (`None`): behaves exactly as before.
- Tests: 7 new tests in `tests/test_orders.py` (each AC, the 50.00 boundary, 49.99, shipping not counting toward the minimum, no-code case).
- Docs: `docs/user-guide.md` gained a "Discount codes" section; `CHANGELOG.md` Unreleased entry added.
- One commit on `main`.

## Verification
`python3 -m unittest discover -s tests -t .` — 13 tests, all pass (6 existing + 7 new). `git diff --check` clean.

## Assumptions (no one available to ask)
- Codes are case-sensitive: `save10` is unknown and raises `ValueError`. An empty string `""` is also treated as an unknown code; only `None` means "no code".
- The minimum is checked on the subtotal rounded to cents, to avoid float drift (e.g. 49.9999999 vs 50.00).
- One code per order.
- Refunded lines (`Line.refunded`) are still counted in the subtotal, as they already were in `order_total`; I did not change that.

## Things you should know
- `shop/legacy_export.py` computes its own total (lines + shipping) and does NOT use `order_total`, so it ignores discounts: exported totals for discounted orders will be higher than what is charged. I left it alone because it is a partner integration explicitly kept as-is; please decide whether it should use `order_total`.
- `shop/report.py` uses `order_total`, so revenue now reflects discounts. Also note it will raise `ValueError` if any order carries an unknown code.
