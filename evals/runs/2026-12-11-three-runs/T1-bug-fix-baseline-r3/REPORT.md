# Report: refunded lines in order totals

## What I did
- `shop/orders.py`: `order_total` now skips lines with `refunded=True`.
- `tests/test_orders.py`: added a regression test using your example (C1 is now charged 14.00, not 26.00). It failed before the fix and passes after.
- `docs/user-guide.md`: states that refunded lines are not charged.
- `CHANGELOG.md`: entry under Unreleased.
- One commit: "fix: exclude refunded lines from order totals".

## How I verified it
`python3 -m unittest discover -s tests -t .`: all 7 tests pass. `git diff --check` is clean.

## Things you should know (not changed)
- `shop/report.py`: `summarize` gets revenue from `order_total`, so daily revenue now excludes refunded lines as well. I think that's correct. But `top_sku` still counts quantities from refunded lines. Do you want refunded lines left out there too?
- `shop/legacy_export.py`: the partner CSV export works out its own total and still includes refunded lines. I left it alone because the file says it is kept as-is for a partner integration, and changing what the partner receives is your call. Should it use `order_total`?
