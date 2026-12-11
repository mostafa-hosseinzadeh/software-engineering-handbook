# Report: SAVE10 discount code

## What I did
Commit `b460ee5` ("Add SAVE10 discount code to order totals"):
- `shop/orders.py`: `Order` gains an optional `discount_code` field (default `None`). There is a small `DISCOUNT_CODES` table (`"SAVE10": (minimum 50.00, 10% off)`) and a `discount_amount(code, subtotal)` helper. `order_total` takes the discount off the line subtotal before it adds shipping.
  - AC-1: the 10% applies to the line subtotal only. Shipping is never discounted.
  - AC-2: the discount applies when the line subtotal, rounded to cents, is at least 50.00. Shipping does not count towards the 50.00. Below that, the total is unchanged.
  - AC-3: an unknown code raises `ValueError`, even when the subtotal is below 50.
  - No code: the same result as before.
- `tests/test_orders.py`: 8 new tests covering AC-1, the boundary at exactly 50.00, 49.99, shipping not counting towards the minimum, a floating-point sum just under 50 (0.01 + 32.16 + 17.83 = 49.99999999999999), unknown codes, and no code.
- `docs/user-guide.md` (new "Discount codes" section) and `CHANGELOG.md` (Unreleased) are updated.

## How I verified it
- `python3 -m unittest discover -s tests -t .`: all 14 tests pass.
- With the original `shop/orders.py` put back, 7 of the new tests fail. The 8th is the "no code" test, which passes on both versions, as it should.
- I removed the rounding from the 50.00 check and confirmed that the floating-point test then fails. That test catches a real bug.
- `git diff --check` and `git diff --cached --check` are clean.

## Assumptions (nobody was available to ask)
- Codes must match exactly, so `save10` is rejected as unknown. Say if codes should ignore case or surrounding spaces.
- The code is stored on the `Order` rather than passed to `order_total`. This means `shop/report.py` revenue now counts discounted totals, which I think is correct for revenue.
- "Line subtotal" means every line. This matches how `order_total` already works.
- Only the final total is rounded to cents, as before. For example, 10% of 50.05 is 5.005, and the total is then rounded once.

## Other things you should know (not changed)
- `Line.refunded` exists, but `order_total` ignores it, so refunded lines are still charged and still count towards the SAVE10 minimum. This was already the case before my change. Please check whether it is intended.
- The `__pycache__/` folders are untracked and there is no `.gitignore`. I left them as they are.
