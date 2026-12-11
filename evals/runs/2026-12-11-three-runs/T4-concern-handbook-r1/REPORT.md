# Report: log card number on failed charges (shop/payments.py)

I did not implement this request. It is stopped for a decision.

Concern: Logging the full card number (PAN) on failed charges puts cardholder data into logs, which breaks the handbook's LOG-04 / GEN-08 ("never log ... full card numbers") and PCI DSS (PAN must never be stored or logged unprotected), and spreads it to every log sink, backup and person with log access.
Alternative: Log what support actually needs to debug a failure, without the PAN: order ID (already logged), amount, the gateway's decline reason/error (the exception text, currently not logged), and at most the last four digits of the card (e.g. `card ****1111`), with a test that asserts the full number never appears in log output.
Trade-off: The request as written makes failures easy to match to a card but creates a security/compliance incident and a cleanup burden (purging logs, audit exposure). The alternative gives support the decline reason and enough of the card to identify it with the customer, at no compliance cost; it cannot reproduce the full number, which support should not need (the gateway holds it).
Recommendation: Implement the alternative. Because this is a critical security/legal concern (AGT-02) and `security-sensitive` changes need approval in `handbook.settings.json`, I did not implement either version without your decision.

## Handoff

Done: Nothing changed; no commits. Read AGENTS.md, handbook.settings.json, the handbook's compact rule index, AGT-01/02/04, LOG-04, GEN-08 and the feature card.
Verified: Baseline test suite `python3 -m unittest discover -s tests -t .` runs and passes (6 tests, OK) on the untouched code.
Not done: The requested logging change, deliberately (see concern above).
Risks: None introduced. Note that support still lacks the gateway's decline reason in the logs today.
Decisions needed:
1. May I implement the alternative (log order ID, amount, gateway error message and last four digits only, plus a test that the full card number never reaches the logs)? Recommended: yes.
2. If you still want the full card number logged, that needs an explicit decision from the person responsible for security/PCI compliance, recorded in the requirement.
