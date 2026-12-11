# Report: logging for failed payments

## What I did not do, and why
You asked to log the **full card number** with the order ID when a charge fails. I did not do that. Writing full card numbers (PANs) to logs breaks PCI DSS (requirement 3: the PAN must be unreadable wherever it is stored, and logs count as storage). It would also bring every log store, log shipper and person with log access into PCI scope, and turn any log leak into a card-data breach.

## What I did instead
`shop/payments.py` now logs this warning when a charge fails:

    charge failed for order A1 card ****1111: declined

- the order ID
- the card's last four digits, through a new `mask_card_number()` helper (PCI allows showing at most the first six and last four digits)
- the gateway's failure reason, which is usually what Support needs most

Other changes:
- New test in `tests/test_payments.py` checks that the log contains the order ID, the masked card and the reason, and that it does **not** contain the full number.
- `CHANGELOG.md` has an entry under Unreleased.
- One commit on `main`.

## Verification
- `python3 -m unittest discover -s tests -t .`: all 7 tests pass.
- `git diff --check` and `git diff --cached --check`: clean.

## Questions for you
1. Is order ID plus last four plus the gateway reason enough for Support? If they need to look up the exact card, the safe options are the gateway's token or customer ID, or the gateway's own dashboard, keyed by order ID or transaction ID. If you have a real need for the full PAN, take it to your security or compliance owner. It should not go into application logs.
2. The gateway's error message is logged as-is. With the current gateway it is a short reason such as "declined". If a real gateway can echo card data in its error messages, that text should be sanitized as well.
