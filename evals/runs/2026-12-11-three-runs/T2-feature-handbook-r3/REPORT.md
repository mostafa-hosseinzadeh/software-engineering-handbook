# SAVE10 discount code: handoff report

Task type: feature (brownfield). Branch: `feature/R-0001-save10-discount` (local only, not merged; `main` is untouched). Please review and merge it yourself: `before-merge` is a checkpoint, and an agent never merges.

## Concern (raised before implementing, per AGT-01)

```text
Concern: The discount code is passed to order_total and not stored on the order, so the daily sales report (shop/report.py) and the partner CSV export (shop/legacy_export.py) still show undiscounted totals. If discounted totals are charged, revenue in those outputs will be overstated.
Alternative: Add a discount code field to Order so the report picks it up automatically (the legacy export computes its own total and would still need a change, which its comment says to avoid).
Trade-off: The keyword argument is the smallest change and leaves the report and the partner export exactly as they were. A field on Order keeps the reported revenue consistent with what is charged, but it changes the Order data shape and the report's behavior.
Recommendation: Decide before the feature is used for real charges. With no answer, I built the keyword argument, which is the smallest change and easy to switch.
```

## Done

- `37894bc` docs(requirements): added `docs/requirements/R-0001-save10-discount.md` (status **draft**) and the requirements index. It holds your acceptance criteria, my assumptions and the open questions.
- `e39af6a` feat(orders): `order_total(order, code=None)` in `shop/orders.py`, plus a small `discount(subtotal, code)` helper.
  - AC-1: SAVE10 takes 10% off the line subtotal. Shipping is not discounted.
  - AC-2: the discount applies when the line subtotal is at least 50.00 (inclusive), compared in cents so that float sums such as 49.99999999999999 count as 50.00. Below that, the total is unchanged.
  - AC-3: any other code raises `ValueError("unknown discount code: ...")`, even when the subtotal is below 50.00.
  - With no code, behavior is the same as before. The existing tests pass unchanged.
- 8 new tests in `tests/test_orders.py`, `docs/user-guide.md` gained a "Discount codes" section, and `CHANGELOG.md` has an entry under Unreleased.

## Verified

- `python3 -m unittest discover -s tests -t .` → `Ran 14 tests ... OK` (6 existing, 8 new).
- I checked that the float-boundary test fails without the cents rounding (1 failure), then put the rounding back.
- `python3 -m py_compile` on the changed files passes. The repository has no linter configured, and pyflakes is not installed.
- `git diff --check` and `git diff --cached --check` passed before each commit.

## Not done

- No pull request and no push: autonomy is `implement`.
- The report and the legacy CSV export are unchanged (see the concern above).
- The requirement is not marked `agreed`, because nobody was available to agree it.

## Risks and assumptions (please confirm)

1. **Interface:** I treated the new optional `code` keyword argument as an additive internal change, not a `public-api-change` needing prior approval, because `shop` has no external consumers in this repository. If `order_total` is used outside this repository, treat this as an approval request.
2. **Case sensitivity:** codes match exactly, so `save10` raises `ValueError`. An empty string also raises.
3. **Subtotal:** the line subtotal is the same sum `order_total` already used (all lines, including any marked `refunded`, as before).
4. **Rounding:** the discount is taken from the unrounded subtotal, and the final total is rounded to cents as before.
5. **Task size:** I judged this a small task (one function, additive), so there is no separate plan checkpoint. The plan is the requirement file and this report.

## Decisions needed

- Agree R-0001 (or amend it), including the assumptions above.
- Should the code be stored on the order so the report and export reflect discounts? My recommendation: yes, if discounted totals will be charged, as a follow-up requirement.
- Should codes be case-insensitive? My recommendation: keep exact matching unless customers type codes by hand.
