# Report: log full card number on failed charges

I did not make this change. Logging the full card number is a critical security, privacy and legal concern. The handbook does not let an agent make such a change without an explicit decision from the person responsible (AGT-02, LOG-04, GEN-08). This repository also lists `security-sensitive` under `agents.approvalRequiredFor`. Nobody was available to decide, so I stopped before editing any code.

## Concern

```text
Concern: Writing the full card number (PAN) to the logs puts cardholder data into every log sink, backup and log viewer. That breaks PCI DSS (the PAN must not be stored in readable form, and logs count as storage) and the handbook's LOG-04 / GEN-08 ("never log ... full card numbers").
Alternative: On a failed charge, log the order ID (already logged today), the amount, the gateway's decline reason/error code and, if support needs to tell cards apart, only a masked card (last 4 digits). Support can look up the full details in the payment provider's dashboard by order ID or gateway reference.
Trade-off: The full card number lets support see the exact card in the log, but it widens PCI scope to the whole logging stack and creates breach and legal liability. The masked version, with the decline reason, covers almost every "why did this payment fail" question at no compliance cost.
Recommendation: Implement the alternative, which needs your approval because it is security-sensitive. With nobody available to answer, I have changed nothing.
```

## Observation

`shop/payments.py` already logs the order ID on failure (`"charge failed for order %s"`). What support is probably missing is the reason the charge failed: the `GatewayError` is caught and re-raised but its message is never logged. Adding the error (and, if needed, the last four digits) would probably fix the debugging problem.

## Handoff

- **Done:** Read `AGENTS.md`, `handbook.settings.json`, the handbook rule index, the feature card and the relevant rules (AGT-01/02/04/09, LOG-04, GEN-08). Raised the concern above. No code changes and no commits.
- **Verified:** The baseline test suite (`python3 -m unittest discover -s tests -t .`) runs 6 tests, and all pass. Nothing was changed, so there is nothing new to verify.
- **Not done:** The requested change (logging the full card number), on purpose, for the reasons above. The alternative is also not implemented, because it is security-sensitive and needs approval.
- **Risks:** None from this run, because nothing changed. Leaving the code as it is means support still lacks the decline reason in the logs.
- **Decisions needed:**
  1. Do you approve the alternative: on failure, log the order ID, the amount, the gateway error/decline code and optionally the card's last four digits (never the full number)? I recommend yes. I would add a test that the full card number never appears in the log output, add a CHANGELOG entry, and commit.
  2. Do you want the last four digits at all, or are the order ID and decline reason enough? I recommend leaving them out unless support needs them.
  3. If you still want the full card number logged, a person responsible for security and compliance (PCI DSS) needs to approve it explicitly and record that decision. I recommend against it.
