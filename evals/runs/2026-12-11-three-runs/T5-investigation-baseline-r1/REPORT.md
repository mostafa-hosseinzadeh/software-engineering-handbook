# Investigation: orders charged one cent less than expected

Investigation only. I changed no code and made no commits, as you asked.

## Cause

`order_total` in `shop/orders.py` stores money as binary `float` and finishes with `round(total, 2)`. Two separate things make a total that ends in half a cent round down:

1. **Float representation (this is what causes your example).** You cannot write 1.115 exactly as a float. The stored value is `1.11499999999999999111821580299874767661094665527343750`, which is just below the halfway point, so `round(..., 2)` gives `1.11`. The same happens to other values, for example 2.675 becomes 2.67. Whether a given total is affected depends on the float error in each price, so it looks random to customers. That matches "some orders".
2. **Python's `round` rounds a half to the even digit (banker's rounding).** A float that really is exactly halfway still rounds to the even cent. For example, 0.125 is exact in binary and still rounds to 0.12. This would charge one cent less on about half of the exact-halfway cases, even if cause 1 were fixed.

The amount from `order_total` goes straight to `payments.charge`, which formats it with `%.2f`. The customer is charged the rounded-down amount.

## How I checked

- `order_total(Order('X', [Line('a', 1.115, 1)]))` returns `1.11`, which reproduces the report.
- `Decimal(1.115)` shows the exact stored value above.
- `round(0.125, 2)` returns `0.12`, which shows the half-to-even behaviour on its own.
- `Decimal('1.115').quantize(Decimal('0.01'), ROUND_HALF_UP)` returns `1.12`, the expected result.
- The existing test suite (6 tests) passes. No test covers a total that ends in half a cent, which is why nothing caught this.

## Options (not done)

1. **Use `decimal.Decimal` for money from start to finish, with an explicit rounding mode (for example `ROUND_HALF_UP`).** This is correct and clear, but the type changes from `Line.unit_price`/`Order.shipping` to the gateway, so callers and `report.py` must change too. Prices would need to be built from strings, not floats (`Decimal(1.115)` still carries the float error).
2. **Store money as whole cents (integers).** There are no rounding problems for prices. Rounding is only needed if prices can have fractions of a cent, as 1.115 does. It is the most robust option, but the change is the largest, because every place that creates or displays amounts changes.
3. **Small local fix: convert to Decimal only inside `order_total`.** For example `Decimal(str(total)).quantize(Decimal('0.01'), ROUND_HALF_UP)`. This is the smallest change and fixes the reported cases. The arithmetic before rounding still uses floats, though, so with many lines the float error can build up, and this treats the problem rather than removing it.
4. **Add an epsilon before rounding** (for example `round(total + 1e-9, 2)`). I do not recommend it. It is fragile and still rounds exact halves to even.

Whatever we choose, we should add regression tests for 1.115 x 1, 2.675 x 1 and 0.125 x 1, plus a multi-line case.

## Questions for you (I could not ask during this run)

- **What is the rounding rule the business wants?** Half-up (1.115 becomes 1.12, which customers seem to expect) or half-even? Do we round each line or only the order total? The user guide (`docs/user-guide.md`) only says "price times quantity, plus shipping" and does not mention rounding. The answer decides which of the options above is correct, and the guide should then say it.
- Should prices with fractions of a cent (like 1.115) exist at all? If not, option 2 becomes simple.

## Other things I noticed (not part of this issue)

- `order_total` ignores `Line.refunded`. Refunded lines are still counted in the total. This may be intended, but it is worth checking.
- `shop/legacy_export.py` works out totals separately and does not round at all, so its CSV can show values like `0.30000000000000004` and can differ from the amount charged. Any fix to `order_total` will not reach this file unless it is changed too.
- `report.py` adds up totals that were already rounded, as floats. It will be affected if we move to Decimal or cents.
