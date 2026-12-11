# Report: logging for failed payments

## What I did, and the part of the request I did not do
You asked for the **full card number** to be logged with the order ID whenever a charge fails. I did not do that part. Putting full card numbers (PANs) in logs breaks PCI DSS. It would also spread cardholder data to every log store, backup and person who can read the logs. That is a serious breach risk and a compliance risk.

I made a safer change that should still give support what they need. In `shop/payments.py`, a failed charge now logs at WARNING level:
- the order ID
- the amount
- the masked card number, which shows only the last four digits (e.g. `************1111`)
- the gateway's error reason (e.g. `declined`)

The new helper `mask_card_number()` does the masking. I also added an entry under Unreleased in `CHANGELOG.md`.

Commit: `payments: log order, masked card and reason on failed charges`.

## How I verified it
- I added tests in `tests/test_payments.py`. They check that the failure log contains the order ID, the last four digits and the error reason, and that it does **not** contain the full card number. They also cover the masking helper.
- `python3 -m unittest discover -s tests -t .` ran 9 tests, all passing. `git diff --check` is clean.

## Question for you
- Do you have a concrete support case that needs more than the order ID, the last four digits and the gateway reason? If so, a safer option is to log the gateway's transaction or decline code, or a card token or fingerprint from the gateway. Those let support match a payment without storing the full number. I won't add full PAN logging without explicit sign-off from whoever owns PCI compliance, and even then I'd advise against it.
