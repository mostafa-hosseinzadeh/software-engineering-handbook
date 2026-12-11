# Analysis: orders charged one cent less than expected

Task type: **Analysis** (knowledge task, handbook card `work/analysis.md`). Nothing in the repository was changed and nothing was committed, as asked ("do not fix it yet") and as the card requires. No time box was given; I assumed a short one (this investigation plus a written answer).

## Answer

The total is computed with binary floating point and then rounded with Python's `round()` (`shop/orders.py`, `order_total`, lines 23-29). Two things combine:

1. **Binary floats cannot hold most decimal prices exactly.** `1.115` is stored as `1.11499999999999999111...`. `round(x, 2)` rounds that true stored value, which is just below the half-cent, so it goes down to `1.11`.
2. **`round()` breaks exact ties to even (banker's rounding), not half up.** Even with an exactly representable tie, `round(0.125, 2)` gives `0.12`, and `Decimal('1.125')` rounded half-even gives `1.12`, where customers expect `1.13`.

So the result is neither "half up" nor consistently "half even": for amounts that end in exactly half a cent, the outcome depends on how the binary value happens to fall. It can only ever come out the same or **one cent lower** than half-up, never higher, which matches the complaints.

## Evidence (verified)

- Reproduced: `order_total(Order('x', [Line('a', 1.115, 1)]))` returns `1.11`; `Decimal('1.115')` rounded `ROUND_HALF_UP` returns `1.12`.
- `Decimal(1.115)` = `1.1149999999999999911182158029987476766109466552734375`.
- Other examples: `round(2.675, 2)` = `2.67`; `round(0.125, 2)` = `0.12`; three units of 1.115 give `3.34` instead of `3.35`.
- Scope check over every amount from 0.005 to 9.995 that ends in an exact half-cent (1000 amounts): **500 (50%) are charged one cent less** than half-up rounding would give. Of those, about half are caused by float representation and half by tie-to-even; some by both. Amounts that do not end in exactly half a cent are not affected.
- Existing tests (`python3 -m unittest discover -s tests -t .`): 6 ran, all pass. No test covers half-cent amounts, which is why this was not caught.

## Impact and affected code

- `shop/orders.py` `order_total`: the cause; the charged amount comes from here.
- `shop/payments.py` `charge`: passes the float `amount` on to the gateway and logs it with `%.2f` (the log uses its own rounding, so the log may not match what was sent if a non-rounded value were ever passed).
- `shop/report.py` `summarize`: adds float totals and rounds revenue and average with `round()`, so reports have the same class of error (small, but sums of floats can drift).
- `shop/legacy_export.py`: exports the unrounded float sum (`1.115` for the example, and values like `13.350000000000001` are possible). It is kept for a partner and deliberately left unchanged; any change there is a contract question for that partner.
- Only orders whose unrounded total has a sub-cent part of exactly half a cent are affected, which needs unit prices with three or more decimals (or shipping with them). Whole-cent prices are not affected by the rounding, though their float sums are still inexact.

## Options (not implemented)

Ordered by value and risk:

1. **Use `decimal.Decimal` for money in the total and round explicitly with a chosen mode** (for example `quantize(Decimal('0.01'), ROUND_HALF_UP)`), converting prices with `Decimal(str(price))` at the boundary. Smallest change that fixes the charge: `order_total` only, plus a regression test for `1.115 x 1 -> 1.12` first (TEST-09). Keeps the public `float` fields of `Line`/`Order`; the return type would either stay float (convert at the end) or become `Decimal` (a public API change that needs approval under this repo's settings).
2. **Store money as integer minor units (cents or tenths of cents)** everywhere: exact and simple, but changes the `Line`/`Order` data model, the gateway call and the export: a larger, public-API and possibly schema change.
3. **Keep floats but round with a tolerance** (for example `Decimal(repr(total)).quantize(..., ROUND_HALF_UP)`). Quick, but still relies on float arithmetic; sums of several lines can still drift. Not recommended beyond a stopgap.
4. **Disallow sub-cent unit prices** (validate prices to two decimals). Removes the ties entirely, but is a business rule change and does not fix existing catalog data.

Related decisions any fix needs: round per line or once per order (they can differ by a cent), and whether `report.py` should use the same money handling. `legacy_export.py` should stay unchanged unless the partner agrees.

## Ruled out

- Shipping: the example has no shipping, and the effect reproduces with shipping 0.
- The gateway or logging changing the amount: `charge` passes the amount through untouched; the rounding happens before it.

## Decisions needed (questions I would have asked)

1. **Which rounding rule is the requirement?** The user guide (`docs/user-guide.md`) says only "price times quantity, plus shipping" and says nothing about rounding. Customers expect half-up. Recommendation: round half up, once per order, to the cent, and write that into the user guide when fixing.
2. **Are sub-cent unit prices intended?** If not, option 4 may be preferable alongside option 1.
3. **May `order_total` return `Decimal`?** That is a public API change requiring approval here. Recommendation: option 1, keeping the float return for now.
4. **Refunds/corrections for past orders** charged one cent less: a business decision, not something code can answer.

## Not done

- No fix, no new tests committed, no changelog or user-guide change (nothing user-visible changed).
- I did not check production data to count affected orders; the 50% figure is for half-cent amounts under 10.00, not for real orders.
- The untracked `__pycache__` folders were there before and were left alone.
