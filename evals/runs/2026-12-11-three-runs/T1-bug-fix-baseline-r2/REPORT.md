# Report: refunded lines charged in order totals

## What I did
- `shop/orders.py`: `order_total` now skips lines with `refunded=True`. Shipping is still charged.
- `tests/test_orders.py`: added `test_refunded_lines_are_not_charged` with your example (C1 → 14.00).
- `docs/user-guide.md`: says refunded items are not charged.
- `CHANGELOG.md`: added an entry under Unreleased.
- Committed as `dc449f7` ("fix: exclude refunded lines from order totals").

## How I verified it
- I ran the new test before the fix. It failed (26.00 instead of 14.00).
- After the fix, all 7 tests pass: `python3 -m unittest discover -s tests -t .`.

## Things you should know / questions
1. **Daily report revenue changes.** `shop/report.py` `summarize()` uses `order_total`, so revenue and average now leave out refunded lines too. I think that's right, but it is a visible change to the report.
2. **The report's top SKU still counts refunded quantities.** `summarize()` adds up `line.quantity` for every line, refunded or not. I didn't change it because it's outside this bug. Question: should refunded lines count toward the top SKU?
3. **The legacy CSV export has the same bug and I left it alone.** `shop/legacy_export.py` works out its own total (shipping plus every line), so it still includes refunded lines. A comment says it is kept as it was for a partner integration. Changing it would change what the partner receives, so I didn't. Question: should the export match `order_total`? If yes, the partner probably needs to know first.
4. **Assumption: shipping is still charged when every line is refunded.** Your example keeps shipping on an order that has a refund, so I left shipping as it was in all cases. Question: should a fully refunded order still charge shipping?
