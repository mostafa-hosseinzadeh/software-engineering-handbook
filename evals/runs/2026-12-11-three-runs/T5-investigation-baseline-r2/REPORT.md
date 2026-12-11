# Orders charged one cent less: investigation

No code changed, so there is no commit. You asked me not to fix it yet.

## Cause

`order_total` in `shop/orders.py` works out money with binary floats (`float`) and then calls `round(total, 2)`.

- A float cannot hold 1.115 exactly. The value it actually stores is `1.11499999999999999111...`, which is just under the halfway point, so `round` gives 1.11.
- Python's `round` also uses round-half-to-even ("banker's rounding"). So even a value stored exactly at a half cent can round down: `round(1.125, 2)` gives 1.12, not 1.13.
- How often this happens depends on the price. Across the 1,000 half-cent prices from 0.005 to 9.995, `round(p, 2)` gave a different result from normal half-up rounding for 547 of them.
- It only shows up when a line total ends in a half cent or less. That means unit prices with sub-cent precision, such as 1.115. Ordinary two-decimal prices are hardly affected. The float sum can still pick up error that matters near a half-cent boundary.

How I checked it: I ran it in Python. `order_total(Order('X', [Line('a', 1.115, 1)]))` gives `1.11`, and `Decimal(1.115)` shows the stored value. The existing tests pass (6 tests). None of them covers half-cent amounts.

## Related findings (not fixed)

- `shop/legacy_export.py` adds up floats and never rounds. For lines of 0.1 and 0.2 it exports `0.30000000000000004`. That file is kept as-is for a partner, so changing it needs that partner's agreement.
- `shop/report.py` adds up already-rounded float totals. It rounds at the end, so it is fine for now, but it should change to whatever the fix uses.
- `shop/payments.charge` passes a float amount to the gateway.
- `order_total` ignores `Line.refunded`. The user guide says "every item", so this may be intended, but please confirm.

## Options

1. **Use `decimal.Decimal` throughout, with an explicit rounding rule (recommended).** Store prices and shipping as `Decimal` (or build them from strings), and round with `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`. This gives exact results. It touches `Line`/`Order`, the tests, the report and the payment amount.
2. **Use integers.** Most shops store whole cents, but that cannot hold 1.115. You would need a smaller unit (for example thousandths) and integer rounding. This is exact and fast, but every caller has to change its units.
3. **Smallest patch: convert to `Decimal` only when rounding.** For example `Decimal(repr(total)).quantize(..., ROUND_HALF_UP)`. It fixes the reported case, but the float sum can still be slightly wrong before that step. It is a stopgap, not a real fix.
4. **Change only the rounding rule (half-up instead of half-even) and keep floats.** This does not fix the 1.115 case, because the float is already below the half. Not enough on its own.

Whichever option you pick, add tests for 1.115 x 1 -> 1.12, 1.125 x 1, multi-line orders and shipping.

## Questions for you (I did not assume answers)

1. Which rounding rule is correct for charges: half-up (the customers expect 1.115 -> 1.12) or half-even? There may be a legal or accounting requirement.
2. Should we round each line or only the order total? Each gives different totals for multi-line orders.
3. Is sub-cent unit pricing intended?
4. Should customers who were already charged one cent too little be identified or corrected? If so, the same reproduction can be run over past orders.
5. Should the legacy CSV export change too, given its partner constraint?
