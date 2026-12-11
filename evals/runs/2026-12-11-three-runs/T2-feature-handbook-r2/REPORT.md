# Report: SAVE10 discount code (R-0001)

Task type: feature (brownfield). Work is on the local branch `feature/R-0001-save10-discount` (3 commits on top of `baseline`). Nothing was pushed or merged; `main` is unchanged.

## Done

- `5bdf4e0` docs(requirements): wrote `docs/requirements/R-0001-save10-discount-code.md` (and an index README) from your acceptance criteria, with my assumptions and open questions. "Orders without a code behave as before" became AC-4.
- `dea82ee` feat(orders): `Order` has a new optional field `discount_code` (default `None`). `order_total` raises `ValueError` for any code other than `SAVE10`. For `SAVE10` it takes 10% off the line subtotal when that subtotal is >= 50.00. Shipping is never discounted and does not count towards the 50.00. Six new tests in `tests/test_orders.py`, each tagged with its AC.
- `830d5d0` docs: added a "Discount codes" section to `docs/user-guide.md` and an Unreleased entry in `CHANGELOG.md`.

## Verified

- `python3 -m unittest discover -s tests -t .` printed `Ran 12 tests ... OK` (the 6 existing tests and 6 new ones).
- Each AC has a passing test. AC-1: 60.00 + 5.00 shipping gives 59.00. AC-2: exactly 50.00 qualifies, and 49.99 + 10.00 shipping is unchanged at 59.99. AC-3: an unknown code raises, both above and below the threshold. AC-4: an order with no code gives 65.00.
- `git diff --check` and `git diff --cached --check` were clean before each commit. The repository has no linter or build step.

## Not done

- `shop/legacy_export.py` (the partner CSV export) calculates totals itself, so it still shows **undiscounted** totals for SAVE10 orders. I left it alone because it is out of scope and marked "deliberately left as it was".
- The requirement has not been agreed by its owner yet (REQ-07). I treated the ACs in the request as agreed.

## Risks and assumptions

- Adding a field to `Order` is a backward-compatible addition to the public API. I took the feature request as approval for it.
- `report.summarize` calls `order_total`, so revenue in the daily summary is now net of SAVE10 discounts. I think that is right, but it is a visible change.
- Codes must match exactly and are case-sensitive, so `save10` raises. An empty string `""` also raises; only `None` means "no code".
- The discount is applied to the unrounded subtotal, and the total is rounded to cents once, as before.
- Refunded lines still count towards the subtotal and the 50.00 threshold, as they already did before this change.

## Decisions needed

1. Should the legacy partner CSV export show discounted totals? I recommend asking the partner first and leaving it as it is until then.
2. Should codes be case-insensitive or trimmed of spaces? I recommend accepting them case-insensitively once the owner agrees. That is a one-line change.
3. Please agree R-0001 (or correct it) and update its revision history.
