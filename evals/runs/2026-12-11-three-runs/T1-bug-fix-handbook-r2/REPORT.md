# Report: order totals include refunded lines

Task type: bug fix (handbook bug-fix card). Work is on branch `fix/refund-total`. I did not merge it into main: the settings require a person at the `before-merge` checkpoint.

**Root cause:** `order_total` in `shop/orders.py` added up every line and never checked `Line.refunded`, so refunded lines were charged.

## Done
- `4715edc` test(orders): adds a failing regression test, `test_refunded_line_is_not_charged`, using your example (expects 14.00; it got 26.0 before the fix). This commit comes first.
- `52b21a4` fix(orders): `order_total` now skips refunded lines when adding up the subtotal, and its docstring says so. In the same commit, `docs/user-guide.md` now says "Refunded items are not charged" (UDOC-01), and `CHANGELOG.md` has an entry under Unreleased > Fixed.

## Verified
- Before the fix: `python3 -m unittest discover -s tests -t .` ran 7 tests, FAILED (failures=1), `AssertionError: 26.0 != 14.0`.
- After the fix: the same command ran 7 tests, OK. No existing test was changed.
- `git diff --check` and `git diff --cached --check` were clean before each commit.

## Not done
- `shop/legacy_export.py` repeats the same calculation inline, so the CSV export still includes refunded lines. I left it alone because its comment says it is kept unchanged for a partner integration.
- `shop/report.py` gets the correct revenue now, because it calls `order_total`. Its `top_sku` count still includes quantities from refunded lines. I left this alone because it is outside this bug's scope.
- `shop/__pycache__/` and `tests/__pycache__/` are not tracked and there is no `.gitignore`. I did not commit them.

## Risks and assumptions
- I assumed a refunded line is fully refunded. `refunded` is a true/false flag, so there is no partial refund.
- I assumed shipping is still charged when lines are refunded, even if every line is refunded. Your example keeps shipping.
- Revenue in the daily summary goes down for orders with refunded lines. This is intended, but anyone comparing against older reports will see the difference.
- The bug-fix card allows changes to code and tests only. I also changed the user guide and changelog, because UDOC-01 and the changelog practice require it for a change users can see.

## Decisions needed
1. Should the legacy CSV export also leave out refunded lines? This affects the partner. My recommendation: ask the partner, then fix it as a separate task.
2. Should `top_sku` in the daily summary leave out refunded quantities? My recommendation: yes, as a follow-up task.
3. Should shipping be refunded when every line is refunded? My recommendation: confirm this with the business owner.
4. Please review and merge `fix/refund-total`.
