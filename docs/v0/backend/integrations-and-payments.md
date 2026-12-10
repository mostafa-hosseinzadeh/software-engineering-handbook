# Integrations and payments

## INT-01 — Resolve provider and validation messages through one shared store

**Applies when:** returning provider or validation messages · **Enforcement:** test · **Check:** missing messages are stored untranslated and returned as original text.

Provider error messages and validation messages shown to users are resolved through a single shared message store and its library, not through ad hoc strings in each service.

- Look up the message through the shared library, keep it in a meaningful local and return it through the project's existing result contract.
- When a provider message is not in the store, add it with the **original provider text preserved** and its **translation empty (`null`)**. Never invent a translation or copy the original into the translation field.
- When the translation is empty, the shared library itself returns the original provider text. Callers use the library's result directly and do not add their own fallback.
- Translations are reviewed and edited through an administrative tool. Never overwrite existing translations from application code.

Preserve validation order, error codes and error channels. Verify: insertion of a missing message with an empty translation, return of the original text, preservation of existing translations, and retrieval of a translation after it is reviewed.

## INT-02 — Assign authorization checks to one owning layer

**Applies when:** adding authorization checks · **Enforcement:** review · **Check:** role checks exist only in the owning layer.

Role and permission checks for an operation belong to one clearly designated layer (for example the administrative front service that the user calls). Do not repeat those role checks in downstream services. Downstream services still enforce service authentication, input validation and business eligibility.

## INT-03 — Never fulfil a paid service without a verified payment

**Applies when:** delivering a paid external service · **Enforcement:** test · **Check:** no path delivers without a verified positive payment.

An external service that costs money is never delivered without payment.

- Before final confirmation or delivery, verify a successful, matching, **positive-amount** payment through the project's established payment integration, and keep a reference to its ledger entry.
- A discount or voucher must leave a positive amount to pay. Reject full or excessive coverage through the existing validation contract; do not silently reduce the discount, fabricate a transaction or mark an unpaid order as paid.
- Enforce the rule at checkout, at payment confirmation and callbacks, and in background reconciliation, so previously saved or replayed orders cannot bypass it.
- Preserve the payment owner, advice/reversal rules and historical completed-sale and refund records. Quotes, availability checks and temporary holds are not deliveries.
