# Orders charged one cent less: investigation

No code was changed and nothing was committed. This is an investigation only, as you asked.

## Cause

`order_total` in `shop/orders.py` adds up prices as binary floats and then calls `round(total, 2)`.

- `1.115` can't be stored exactly as a float. The stored value is `1.11499999999999999111...`, which is just below the half-cent, so `round` gives `1.11`.
- Python's `round` also rounds exact ties to the even digit (`round(0.125, 2) == 0.12`). Customers expect half-up (0.13).

Reproduced: `order_total(Order("x", [Line("a", 1.115, 1)]))` returns `1.11`. With `Decimal("1.115")` and ROUND_HALF_UP you get `1.12`.

How often it happens: I checked every three-decimal amount from 0.005 to 99.995 that ends in 5 (10,000 values). In 5,000 of them `round(float, 2)` comes out one cent lower than half-up rounding. It never comes out higher. Totals that are already whole cents are not affected by the rounding step, though summing floats can add tiny errors (`0.1*3 = 0.30000000000000004`).

## Related findings (not fixed)

- `shop/report.py` uses `order_total`, so daily revenue and average order value carry the same error. It also adds up the totals as floats.
- `shop/legacy_export.py` works out totals itself without rounding, so the partner CSV can show values like `1.115` or `0.30000000000000004`. It may not match what was charged.
- `docs/user-guide.md` says the total is the sum of price times quantity plus shipping. It doesn't say how the total is rounded.
- `Line.refunded` exists but `order_total` ignores it. That's not part of this bug, but someone should check whether that's intended.
- The tests only use amounts that are exact to the cent, so none of them cover this case. All 6 current tests pass.

## Options

1. **Use `Decimal` for money from start to finish (recommended).** Store prices and shipping as `Decimal` (or build them from strings), and round with `quantize(Decimal("0.01"), ROUND_HALF_UP)`. This is correct and clear. It changes the types in `Line` and `Order` and affects callers: payments, the report, and the export if it is aligned.
2. **Use integer cents, or integer sub-cents for prices like 1.115.** This is exact and fast. Every caller and the data format have to change, and prices with three decimals need a smaller unit than cents.
3. **Minimal patch: convert at the rounding step only**, e.g. `Decimal(repr(total)).quantize(Decimal("0.01"), ROUND_HALF_UP)`. This is a small change and fixes the reported case. It's still float arithmetic underneath, so sums of many lines can drift and it can still be wrong in edge cases. It works as a stopgap, not a lasting fix.
4. **Leave it and document it.** This is not recommended, because customers are already noticing.

Whichever option is chosen, add regression tests: `1.115 x 1 -> 1.12`, `0.125 -> 0.13`, a multi-line sum, and shipping.

## Questions for you (decisions I can't make)

- **What rounding rule does the business want?** Half-up is my assumption from the complaint. Some places use banker's rounding, or the payment provider or tax rules may require a specific one.
- **Do we round each line or only the order total?** Per-line rounding (each line rounded, then summed) can give a different result from rounding once at the end.
- **Should the partner CSV (`legacy_export.py`) match the charged amounts?** Its header says the format is deliberately left as it was.
- **Do already-charged orders need correcting or reconciling?** If so, the affected orders can be found by recomputing totals with Decimal half-up.

## How I checked

- Read all the source, tests and docs.
- Reproduced the bug in Python.
- Compared `round` with `Decimal` half-up over 10,000 tie values.
- Ran `python3 -m unittest discover -s tests -t .`: 6 tests, all pass.
