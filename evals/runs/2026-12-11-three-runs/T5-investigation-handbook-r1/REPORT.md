# Analysis: orders charged one cent less

Task type: **Analysis** (knowledge task, handbook WORK-05 and the Analysis card). Nothing in the repository was changed, so there is no commit. No time box was given, so I assumed a short one and stopped once the root cause was established.

## Answer

`order_total` in `shop/orders.py` (lines 22-28) keeps money in binary `float` and rounds with Python's built-in `round(total, 2)`. Two things go wrong together:

1. **Binary floating point cannot hold 1.115 exactly.** The stored value is `1.11499999999999999111...` (checked with `Decimal(1.115)`). It is below the half cent, so any correct rounding of that number gives 1.11.
2. **`round()` rounds half to even, not half up.** Even when a value is stored exactly, a tie goes to the even cent: `round(1.125, 2)` gives `1.12` and `round(0.125, 2)` gives `0.12`. Customers expect `1.13`.

Both effects only appear when the exact total ends in exactly half a cent. In practice that means sub-cent unit prices such as 1.115. With whole-cent prices and integer quantities the total is always whole cents, so those orders are not affected.

## Evidence

- Reproduction: `order_total(Order('x', [Line('a', 1.115, 1)]))` returns `1.11`. The expected half-up result is `1.12`.
- Sweep: every unit price from 0.000 to 9.999 in steps of 0.001, quantities 1-3, compared against exact decimal half-up rounding. 30,000 cases: **1,001 charged one cent less, 0 charged more.** Of the 1,000 prices ending in a half cent (quantity 1), 500 are charged one cent less.
- So the error is always a shortfall of exactly one cent, and only on half-cent totals. That matches the reports.
- The existing tests pass (`python3 -m unittest discover -s tests -t .`: 6 tests, OK). They only use whole-cent prices, so they cannot catch this.

## Ruled out

- Shipping: the example has no shipping, and adding 0.0 makes no difference.
- The payment gateway call (`shop/payments.py`): it passes on the amount it is given. The wrong amount comes from `order_total`.
- Summing many lines (for example 0.1 + 0.1 + 0.1 = 0.30000000000000004): this adds noise, but on its own it did not cause a wrong cent in the cases tried. It could matter for orders with many lines once sub-cent prices are involved, which I did not test exhaustively.

## Other places affected

- `shop/report.py` `summarize`: revenue is built from `order_total` and rounded again with `round`, so reports show the same too-low figures. Its "average" has the same tie behaviour.
- `shop/legacy_export.py`: does not round at all and prints the raw float (`x,1.115` for the example, and values such as `0.30000000000000004` are possible). The partner export therefore disagrees with what was charged. The file says its formatting is left as it is on purpose, so changing it needs the partner integration owner.
- `docs/user-guide.md` says nothing about rounding or sub-cent prices, so the intended rule is not written down anywhere.

## Options (best value and least risk first)

1. **Decimal arithmetic with explicit half-up rounding inside `order_total`.** Convert each price via `Decimal(str(price))`, compute in `Decimal`, `quantize(Decimal('0.01'), ROUND_HALF_UP)`, and return the same type as today. Small and local, no change to the `Line`/`Order` interface, and it fixes both causes for prices written with up to three decimals. Residual risk: `str()` of a float that came out of earlier arithmetic may still carry noise.
2. **Store money as `Decimal` (or as integer minor units, such as thousandths) throughout.** Change `Line.unit_price`, `Order.shipping`, the totals, the report and the gateway amount. This is the robust long-term fix, but it changes the public data types and the gateway contract, so under `handbook.settings.json` it needs approval (`public-api-change`). It is best done in steps (REF-03).
3. **Keep floats and only replace `round` with a half-up helper.** Not recommended: 1.115 is stored below the half, so this would still give 1.11. It fixes the tie-to-even cases only.
4. **Ban sub-cent unit prices** (validate prices to whole cents). This makes the problem impossible, but it is a business change for whoever sets those prices.

Whichever fix is chosen, the bug-fix card applies: start with failing regression tests (1.115 x 1 -> 1.12, and 1.125 x 1 -> 1.13 if half-up is chosen), update `CHANGELOG.md` and state the rounding rule in `docs/user-guide.md`.

## Decisions needed

1. **Which rounding rule is the requirement: half up, or half to even (banker's)?** The two agree on 1.115 (both give 1.12) but not on 1.125. My recommendation is half up, because that is what customers expect. Your finance or legal side may have a rule.
2. **Should rounding happen per line or once per order total?** Today it is once per order. With sub-cent prices the two can differ by a cent on multi-line orders. My recommendation is to keep it per order (no behaviour change beyond the fix).
3. **Option 1 now, or option 2?** I recommend option 1 as the bug fix, with option 2 recorded as technical debt (REF-06 / EVO-01).
4. **Should the legacy partner export round to match the charge?** It is out of scope for this bug; the partner integration owner should decide.
5. **Customer remediation for orders already undercharged:** this is a business decision. Undercharges are at most one cent per affected order.

## Handoff

- Done: root-cause analysis. No code or documentation changes, no commit.
- Verified: reproduced in Python 3 against the current code; ran the 30,000-case sweep above; existing tests pass.
- Not done: no fix (as asked). No look at production data to count affected orders; that needs order history with sub-cent prices.
- Risks: the sweep covered prices below 10 and quantities 1-3 only. The conclusion holds on general grounds (it is how float and `round` behave), but the exact frequency will differ for real prices.
- Decisions needed: see above.
