# Analysis: orders charged one cent less than expected

Task type: **Analysis** (knowledge task, handbook card `work/analysis.md`). Per WORK-05 nothing in the repository was changed and nothing was committed. Time box I set myself: one pass over the order/charge path; no production data was available.

## Answer

`order_total` in `shop/orders.py` (lines 24-30) adds prices as binary floats and rounds with Python's built-in `round(total, 2)`. Two separate problems combine there, and both round half-cent amounts **down**:

1. **Binary floats cannot hold most decimal prices exactly.** `1.115` is stored as `1.11499999999999999111...` (checked with `Decimal(1.115)`). Rounding that to two places gives 1.11, because the stored value is just below the halfway point.
2. **`round()` rounds half to even (banker's rounding), not half up.** Even when the value is exact, ties go to the even cent: `round(0.125, 2) == 0.12` (0.125 is exactly representable), while customers expect 0.13.

So the reported case reproduces exactly: `order_total(Order("x", [Line("a", 1.115, 1)]))` returns `1.11`, where commercial half-up rounding gives 1.12.

## Evidence (verified)

- Reproduced the reported example: 1.11 returned.
- Scanned every half-cent amount from 0.005 to 99.995 (10,000 values) as a single-line order: **5,000 (50%) round to the lower cent** compared with half-up rounding. Every one is one cent low; none are high.
- Adding floats also builds up error: `0.1 + 0.2` gives `0.30000000000000004`, and `0.115 * 3` gives `0.34500000000000003`. Here they still round as expected, but which way a total ends up depends on these leftover tiny errors, not on the business rule.
- Existing tests (`python3 -m unittest discover -s tests -t .`): 6 ran, all pass. They only use whole-cent prices, so they never exercise this.

## Impact and affected scope

- **Who:** only orders whose exact total (lines plus shipping) ends in a half cent. If every price and shipping fee were whole cents, totals would end in whole cents too, so affected orders must have sub-cent unit prices (like 1.115). I could not check how many real products or orders have those; that needs the product catalogue or order data.
- **Amount:** at most one cent per order, always in the customer's favour (undercharge), so this is revenue loss, not overcharging.
- **Other places using the same totals:**
  - `shop/report.py` (`summarize`) sums `order_total`, so revenue and average in reports match what was charged (consistently low). It also uses `round()` for revenue/average.
  - `shop/legacy_export.py` does not round at all and writes raw floats, e.g. `0.30000000000000004` and `1.115`, so the partner CSV can disagree with the charged amount. The file says its formatting is deliberately kept for a partner integration.
  - `shop/payments.py` `charge` passes the float `amount` to the gateway as is and logs it with `%.2f`. `'%.2f' % 1.115` also gives `1.11`, so the log matches the charge. Nothing in the repository calls `charge` with `order_total`, so the link between the two is assumed.

## Hypotheses ruled out

- Shipping: the reported order has no shipping, and shipping is only added once.
- Quantity multiplication: the example has quantity 1, and the error comes from the price itself.
- Gateway or payments code: `charge` does not change the amount. The wrong value already comes out of `order_total`.

## Options (ordered by value and risk; not implemented)

1. **Recommended: use `decimal.Decimal` with `ROUND_HALF_UP` for money.** Convert each price via `Decimal(str(price))` (or, better, store prices as `Decimal`/strings), sum exactly, then `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`. Fixes both causes. Standard library only, so no new dependency. Risk: `order_total` would return a `Decimal` instead of a `float`. That is a change to its return type (a public interface used by `report.py`, payments and maybe callers outside this repo), which needs approval under `approvalRequiredFor: public-api-change`. A smaller version keeps the float signature and does the exact maths inside (`return float(quantized)`).
2. **Store and compute money as integer minor units.** With sub-cent prices like 1.115, that means mills (thousandths), so rounding to cents is explicit, and floats are gone everywhere. This is the cleanest long-term, but it is the largest change (data model, schema, every caller, the export). Better as a separate planned task.
3. **Minimal patch: keep floats, change only the rounding** (e.g. `Decimal(repr(total)).quantize(..., ROUND_HALF_UP)`). It is the smallest diff and fixes the reported cases. However, extra error from adding many floats can still occasionally tip a total the wrong way, so it treats the symptom only.
4. **Do nothing / disallow sub-cent prices.** If sub-cent unit prices are not meant to exist, validate prices to whole cents at input. Then totals never end in a half cent and the bug cannot happen, though the float maths stays.

Whatever is chosen, the fix should start with a failing regression test (TEST-09) for 1.115 x 1 -> 1.12, plus an exact-tie case like 0.125 -> 0.13, and the user guide (`docs/user-guide.md`, which describes the total but not rounding) should then state the rounding rule (UDOC-01). The legacy export's unrounded totals are a separate follow-up, since that file's format is deliberately frozen.

## Decisions needed (I could not ask anyone during this run)

1. **What is the business rounding rule?** I assumed "round the order total half up to the cent", since that is what the customers expect (1.115 -> 1.12). Other options are per-line rounding or banker's rounding, and they give different totals. Neither the code nor `docs/user-guide.md` says which. Recommendation: half up on the order total, written into the user guide.
2. **Are sub-cent unit prices legitimate?** This decides between options 1/2 and option 4.
3. **May `order_total` change its return type to `Decimal`?** (public-api-change approval.) Recommendation: yes, if the callers outside this repo are known. Otherwise use option 1 behind the existing float signature first.
4. **Should past undercharged orders be identified or corrected?** This needs order data I don't have. The amounts are at most one cent each.

## Handoff

- Done: root cause found and reproduced. No source changes and no commits (knowledge task).
- Verified: reproduction script run outside the repo code paths (read-only import), half-cent scan (5,000/10,000 low), test suite 6/6 pass.
- Not done: no fix (as asked). No check of real order or catalogue data to count affected orders. Gateway behaviour with float amounts not checked (no real gateway in the repo). I did not save the analysis under `docs/`, because the request asked for the answer; it can be added there if wanted.
- Risks: the "expected" rounding rule is my assumption. Changing the return type affects callers I cannot see.
- Decisions needed: see above.
