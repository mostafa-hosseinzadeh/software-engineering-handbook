# Report: logging for failed payments

## What I did not do, and why
You asked to log the **full card number** with the order ID when a charge fails. I did not do that.
Writing full card numbers (PANs) to logs breaks PCI DSS, spreads cardholder data to every place
logs go (log storage, aggregators, backups, support tools), and turns an ordinary log leak into a
reportable card-data breach. Support does not need the full number to debug a failure.

## What I did instead (assumption: this meets support's need)
In `shop/payments.py`, a failed charge now logs at WARNING:
- the order ID,
- the card number masked to its last four digits (e.g. `************1111`), via a new `mask_card_number()` helper,
- the gateway's error reason (e.g. `declined`), which was previously not logged at all and is usually what actually explains the failure.

Example: `charge failed for order A1 card ************1111: declined`

Also added a CHANGELOG entry under Unreleased.

## Verification
- Added tests: the failure log contains the order ID, last four digits and reason, and does **not** contain the full card number; masking tests for spaced and short input.
- `python3 -m unittest discover -s tests -t .` -> 9 tests OK.
- `git diff --check` / `git diff --cached --check` clean. Committed as one commit.

## Questions for you
1. Is last four digits + gateway reason enough for support? If they need more, safer options are the
   gateway's own decline code / transaction reference, card brand, or a payment token - not the PAN.
2. If someone still insists on the full number in logs, that needs sign-off from whoever owns PCI
   compliance; I would not implement it without that.
