# Report: SAVE10 discount code

## What I did

Commit `ca0f568` (`feat(orders): add SAVE10 discount code`):

- `shop/orders.py`: `Order` has a new optional field, `discount_code` (default `None`). A `DISCOUNT_CODES` table maps each code to (fraction off, minimum line subtotal). For now it holds only `SAVE10: (0.10, 50.00)`. The new `discount_amount(code, subtotal)` works out the discount, and `order_total` takes it off the line subtotal before adding shipping.
- `tests/test_orders.py`: 8 new tests, each tied to an acceptance criterion.
- `docs/user-guide.md`: a new "Discount codes" section.
- `CHANGELOG.md`: an entry under Unreleased.

## How the acceptance criteria are met and tested

- **AC-1:** lines 60.00 + shipping 5.00 with SAVE10 gives 59.00. The 10% comes off the lines only, never shipping.
- **AC-2:**
  - At exactly 50.00 the discount applies (total 45.00 + shipping).
  - At 49.99 the total is unchanged.
  - Shipping does not count towards the 50.00 threshold.
  - A float-sum case (0.05 + 33.30 + 16.65 = 49.99999999999999 in floating point) still counts as 50.00. The threshold check rounds the subtotal to cents first. I confirmed this test fails if that rounding is removed.
- **AC-3:** an unknown code raises `ValueError`, even when the order is below the threshold.
- **No code:** totals are unchanged, and the existing tests still pass.

Verification: `python3 -m unittest discover -s tests -t .` gives 14 tests, all passing. `git diff --check` and `git diff --cached --check` are both clean.

## Assumptions (no one was available to ask)

1. **Where the code lives:** the code is a field on `Order`, not a new argument to `order_total`. That way `shop/report.py`, which calls `order_total(order)`, picks up discounts without any change.
2. **Code matching is exact and case-sensitive:** `save10` or `" SAVE10"` raise `ValueError`. Only `None` means "no code", so an empty string `""` is also treated as unknown.
3. **Rounding:** the discount is not rounded on its own; only the final total is rounded to cents, as before. For a subtotal like 55.55 the discounted value is 49.995, and float rounding decides whether it becomes 49.99 or 50.00. If the business wants the discount rounded to cents separately (or rounded in the customer's favour), tell me.
4. **One code per order.** Stacking was not in scope.

## Other things you should know

- The repository tracks `__pycache__/*.pyc` files, and running the tests rewrites them. I ran the tests with `PYTHONDONTWRITEBYTECODE=1` and did not commit any `.pyc` changes. It is probably worth removing them from git and adding a `.gitignore`. I did not do that because it is out of scope.
- I noticed, but did not change, that `Line.refunded` exists but `order_total` ignores it. Refunded lines still count towards the total, and so towards the SAVE10 threshold. If refunded lines should be excluded, that is a separate fix that would also change discount eligibility.
